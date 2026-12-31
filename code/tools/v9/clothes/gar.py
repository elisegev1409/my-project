# patterns of clothes, in centimeters like on a cutting table, and how the pieces are laid around the body before they are sewn
import sys;sys.path.insert(0,'/home/claude/work/v9/g9')
import numpy as np,sim
from sim import Piece,Garment,curve,line,length,at
from scipy.optimize import brentq
class Body:
    def __init__(s,g):
        z=np.load(f'/home/claude/work/v9/g9/body_{g}.npz');s.g=g;s.v=z['v'].copy();s.f=z['f'];s.fix(g);s.W=z['W'];s.J=z['J'];s.ix={str(k):i for i,k in enumerate(z['names'])};s.sdf=sim.sdf(s.v,s.f,name=f'/home/claude/work/v9/g9/sdf_{g}.npz',smooth=.8)
        arm=sum(s.W[:,s.ix[k]] for k in s.ix if any(q in k for q in('UpperArm','Forearm','Hand','Finger')));t=s.v[arm<.3];s.ys=np.arange(.80,1.62,.01);R=[]
        for y in s.ys:
            q=t[abs(t[:,1]-y)<.018];q=q[abs(q[:,0])<.24];R.append((q[:,2].min(),q[:,2].max(),abs(q[:,0]).max()))
        R=np.array(R);s.zc=lambda y:np.interp(y,s.ys,(R[:,0]+R[:,1])/2);s.zr=lambda y:np.interp(y,s.ys,(R[:,1]-R[:,0])/2);s.xr=lambda y:np.interp(y,s.ys,R[:,2])
        s.hps=1.502 if g=='male' else 1.447 # where the shoulder seam meets the neck
        s.nk=(0,s.zc(s.hps))
    def fix(s,g):
        "the man's body came with the low crotch of the trousers it was measured with"
        if g!='male':return
        x,y=s.v[:,0],s.v[:,1];w=np.exp(-(x/.05)**2)*np.clip((y-.675)/.035,0,1)*np.clip((.96-y)/.16,0,1);w=w*w*(3-2*w);s.v[:,1]=y+.082*w
    def j(s,k):return s.J[s.ix[k]]
def arc(P):return P/5.47
def torso_place(B,W,Ad,front,ease=.0,shift=0.,wy=None):
    "a front or back piece bends around the chest; at the shoulders it lies flat on top. wy: half width at every height"
    def f(U):
        x,y=U[:,0]/100,U[:,1]/100;Y=B.hps+y;w=(np.full(len(x),W) if wy is None else np.maximum(wy(U[:,1]),8.))/100;ax=np.maximum(arc(w*4),.1);an=np.clip(x/w,-1.15,1.15)*np.pi/2;t=np.clip((y+Ad/100)/(Ad/100*.72),0,1);t=t*t*(3-2*t);zc=B.zc(np.clip(Y,.84,1.5));a=np.maximum(ax*1.03,B.xr(np.clip(Y,.84,1.3))+.012);b=np.maximum(ax*.80,B.zr(np.clip(Y,.84,1.6))+.012);sg=1 if front else -1
        if wy is not None:
            # a wide skirt starts in waves
            q=np.clip((-y-.45)/.4,0,1)*np.clip((w-.27)/.1,0,1);k=1+.07*q*np.cos(an*2*7);a=a*k;b=b*k
        X=np.sin(an)*a*(1-t)+x*t;Z=np.cos(an)*b*(1-t)+t*np.where(y>-.10,np.maximum(0,(-y-.0)/.10)*b,b)*1.;Z=np.where(t>=1,np.clip(-y/.10,0,1)*b,Z);return np.stack([X,Y,zc+sg*(Z+shift)],1)
    return f
def sleeve_place(B,s,w,cap,top=.015,k=1.,rmin=0,wh=None,L=None):
    "a sleeve rolled around the arm"
    S=B.j(s+' UpperArm').copy();E=B.j(s+' Forearm');H=B.j(s+' Hand');a=E-S;l1=np.linalg.norm(a);a/=l1;a2=(H-E);l2=np.linalg.norm(a2);a2/=l2;sd=1 if s=='L' else -1
    def f(U):
        u,v=U[:,0]/100,-U[:,1]/100;t=v+.0
        W=np.full(len(u),w/100) if wh is None else np.interp(v,[cap/100,L/100],[w/100,wh/100]);W=np.where(v<cap/100,w/100,W);th=np.clip(u/(W/2),-1.1,1.1)*np.pi;r=np.maximum(W/2/np.pi*k,rmin)
        out=[]
        P=np.where((t<l1)[:,None],S+a*t[:,None],E+a2*(t-l1)[:,None]);b=np.clip((t-l1+.05)/.10,0,1)[:,None];d=a*(1-b)+a2*b;d/=np.linalg.norm(d,axis=1,keepdims=True);up=np.stack([-d[:,1]*sd,d[:,0]*sd,np.zeros(len(u))],1);up/=np.linalg.norm(up,axis=1,keepdims=True);fw=np.cross(d,up)*(-1 if s=='L' else 1);fw*=np.sign(fw[:,2:3]);return P+up*(np.cos(th)*r+top*0)[:,None]+fw*(np.sin(th)*r)[:,None]
    return f
def neck_place(B,front,dep,wd,n,h0=0,out=0.,flare=0.,down=False,tilt=0.):
    "a band around the neck. u runs from the left shoulder over the front (or the back) to the right one"
    def f(U):
        u,v=U[:,0]/n,U[:,1]/100;an=u*np.pi;sg=1 if front else -1;a=wd/100+out+v*flare;b=(.062 if B.g=='male' else .056)+out+v*flare;Y=B.hps-dep/100*np.sin(an)**1.3+h0+(v if not down else -v);zc=B.zc(1.5 if B.g=='male' else 1.44)+tilt*np.sin(an);return np.stack([np.cos(an)*a,Y,zc+sg*np.sin(an)*b],1)
    return f
def cap_edges(w,cap):
    "the round top of a sleeve"
    a=curve((w/2,-cap),(w/2*.62,-cap*.98),(w/2*.55,-cap*.10),(w/2*.22,0),(0,0));b=curve((0,0),(-w/2*.25,0),(-w/2*.58,-cap*.10),(-w/2*.66,-cap*.98),(-w/2,-cap));return a,b
def fit_cap(w,target,lo=2,hi=26):
    f=lambda c:sum(length(x) for x in cap_edges(w,c))-target
    if f(lo)>0:return lo
    if f(hi)<0:return hi
    return brentq(f,lo,hi)
def top(B,W=28,L=72,sh=25,slope=5,Ad=26,nw=9.2,nf=9,nb=2.2,sw=40,sl=24,cw=None,cuff=0,cuffw=None,hem=0,hemw=None,neck='rib',nh=2.2,nk=.86,split=False,zipto=None,Wh=None,wa=None,sleeve=True,h=2.4,vneck=0,slit=0,arm_in=0,capk=1.02,hood=0,collar=None,hp=None,yoke=0,pl=0,hips=None,wy_=39,hy_=58,tail=0,roll=0,cg=.36,skirt_=None):
    "everything for the upper body. W half chest, L length, sh shoulder point, Ad depth of the armhole, sw sleeve width, sl sleeve length"
    Wh=Wh or W;P=[];S=[];g=B.g
    def armh(sx):return curve((sx*W,-Ad),(sx*(W-4.5),-Ad+.3),(sx*(sh-3.2-arm_in),-Ad+7),(sx*(sh-2-arm_in),-slope-9),(sx*sh,-slope))
    from scipy.interpolate import PchipInterpolator
    if wa:
        ys=[-L,-hy_,-wy_,-Ad] if L>hy_+4 else [-L,-wy_,-Ad];xs=[Wh,hips or (wa+Wh)/2,wa,W] if L>hy_+4 else [Wh,wa,W];wyf=PchipInterpolator(ys,xs);wy=lambda y:np.where(np.asarray(y)>-Ad,W,wyf(np.clip(y,-L,-Ad)))
    elif Wh!=W:wy=lambda y:np.interp(y,[-L,-Ad],[Wh,W])
    else:wy=None
    def sidep(sx):
        if wa:
            y=np.linspace(-L,-Ad,40);return np.stack([sx*wyf(y),y],1)
        return line((sx*Wh,-L),(sx*W,-Ad))
    def hemc(x0,x1):
        # a shirt is longer in the middle than at the sides
        x=np.linspace(x0,x1,25);return np.stack([x,-L-tail*np.cos(np.clip(x/Wh,-1,1)*np.pi/2)**1.4],1) if tail else line((x0,-L),(x1,-L))
    def cut2(e,p,sx):
        "the side seam stays open at the bottom"
        if not slit:return [(e,p)]
        P_=at(p,np.linspace(0,1,80));k=int(np.argmin(abs(P_[:,1]-(-L+slit))));k=max(1,k);return [('v'+e,P_[:k+1]),(e,P_[k:])]
    def neckc(d):
        if d>4 and roll:return np.vstack([line((nw,0),(0,-d)),line((0,-d),(-nw,0))[1:]]) if 0 else np.vstack([curve((nw,0),(nw*.80,-d*.30),(nw*.36,-d*.70),(0,-d),n=30),curve((0,-d),(-nw*.36,-d*.70),(-nw*.80,-d*.30),(-nw,0),n=30)[1:]])
        if d>4 and vneck:return np.vstack([curve((nw,0),(nw*.8,-d*.45),(0.6,-d+.3),(0,-d),n=24),curve((0,-d),(-.6,-d+.3),(-nw*.8,-d*.45),(-nw,0),n=24)[1:]])
        return np.vstack([curve((nw,0),(nw*.98,-d*.55),(nw*.55,-d),(0,-d),n=24),curve((0,-d),(-nw*.55,-d),(-nw*.98,-d*.55),(-nw,0),n=24)[1:]])
    tip=(sh,-slope);bl=L-hem
    def side_edges(d):return [('hem',hemc(-Wh,Wh))]+cut2('sideL',sidep(1),1)+[('armL',armh(1)),('shL',line(tip,(nw,0))),('neck',neckc(d)),('shR',line((-nw,0),(-sh,-slope))),('armR',armh(-1)[::-1])]+[(e,p[::-1]) for e,p in cut2('sideR',sidep(-1),-1)[::-1]]
    P.append(Piece('back',side_edges(nb),torso_place(B,W,Ad,False,wy=wy),part=0,flip=1))
    if not split:
        P.append(Piece('front',side_edges(nf),torso_place(B,W,Ad,True,wy=wy),part=0))
        S+=[('front',e,'back',e,False) for e in('sideL','shL','shR','sideR')];FA={'L':('front','armL'),'R':('front','armR')}
    else:
        ov=pl # overlap of the button side
        n0=neckc(nf);k=len(n0)//2;nl=n0[:k+1];nr=n0[k:];bot_=-L-tail
        if zipto is None or zipto==1:oL=[('openL',line((0,-nf),(0,bot_)))];oR=[('openR',line((0,bot_),(0,-nf)))];ZP=['open'] if zipto else []
        elif zipto=='btn':oL=[('btnL',line((0,-nf),(0,-nf-1.6))),('openL',line((0,-nf-1.6),(0,bot_)))];oR=[('openR',line((0,bot_),(0,-nf-1.6))),('btnR',line((0,-nf-1.6),(0,-nf)))];ZP=['btn']
        else:
            yz=bot_+zipto*(L+tail-nf);oL=[('openL',line((0,-nf),(0,yz))),('zipL',line((0,yz),(0,bot_)))];oR=[('zipR',line((0,bot_),(0,yz))),('openR',line((0,yz),(0,-nf)))];ZP=['zip']
        if roll:
            # the upper bit of the neck carries the collar, the long rest is the lapel
            ca_=at(nl,np.linspace(0,1,120));kk=int(120*.24);nkL=[('neckL',ca_[:kk+1]),('lapL',ca_[kk:])];nkR=[('lapR',(ca_[kk:]*[-1,1])[::-1]),('neckR',(ca_[:kk+1]*[-1,1])[::-1])]
        else:nkL=[('neckL',nl)];nkR=[('neckR',nr)]
        P.append(Piece('fL',[('hemL',hemc(0,Wh))]+cut2('sideL',sidep(1),1)+[('armL',armh(1)),('shL',line(tip,(nw,0))),]+nkL+oL,torso_place(B,W,Ad,True,wy=wy),part=0))
        P.append(Piece('fR',[('hemR',hemc(-Wh,0)),]+oR+nkR+[('shR',line((-nw,0),(-sh,-slope))),('armR',armh(-1)[::-1])]+[(e,p[::-1]) for e,p in cut2('sideR',sidep(-1),-1)[::-1]],torso_place(B,W,Ad,True,wy=wy),part=0))
        S+=[('fL','sideL','back','sideL',False),('fL','shL','back','shL',False),('fR','shR','back','shR',False),('fR','sideR','back','sideR',False)];FA={'L':('fL','armL'),'R':('fR','armR')}
        S+=[('fL',z+'L','fR',z+'R',True) for z in ZP]
    al=length(armh(1));cap=fit_cap(sw,al*2*capk)
    if sleeve:
        cw=cw or sw*.9;ca,cb=cap_edges(sw,cap)
        for s in'LR':
            n='s'+s;P.append(Piece(n,[('hem',line((-cw/2,-sl),(cw/2,-sl))),('sF',line((cw/2,-sl),(sw/2,-cap))),('capF',ca),('capB',cb),('sB',line((-sw/2,-cap),(-cw/2,-sl)))],sleeve_place(B,s,sw,cap,wh=cw,L=sl),part=1,flip=s=='L'))
            S.append((n,'sF',n,'sB',True));fp,fe=FA[s];S.append((n,'capF',fp,fe,s=='R'));S.append((n,'capB','back','arm'+s,s=='L'))
            if cuff:
                c=cuffw or cw*.6;pl_=sleeve_place(B,s,sw,cap,wh=cw,L=sl);m='c'+s;P.append(Piece(m,[('low',line((-c/2,-sl-cuff),(c/2,-sl-cuff))),('a',line((c/2,-sl-cuff),(c/2,-sl))),('up',line((c/2,-sl),(-c/2,-sl))),('b',line((-c/2,-sl),(-c/2,-sl-cuff)))],(lambda pl_,c,s:lambda U:sleeve_place(B,s,c,1,wh=c,L=sl+cuff,rmin=.035)(U))(pl_,c,s),part=2,flip=s=='L'))
                S.append((m,'up',n,'hem',True));S.append((m,'a',m,'b',True))
    if hem:
        c=hemw or Wh*.86;hp_=torso_place(B,W,Ad,True);bp_=torso_place(B,W,Ad,False);sc=lambda f:lambda U:f(U*np.array([Wh/c,1]))
        if not split:P.append(Piece('hF',[('low',line((-c,-L-hem),(c,-L-hem))),('a',line((c,-L-hem),(c,-L))),('up',line((c,-L),(-c,-L))),('b',line((-c,-L),(-c,-L-hem)))],sc(hp_),part=2));S.append(('hF','up','front','hem',True))
        else:
            P.append(Piece('hL',[('low',line((0,-L-hem),(c,-L-hem))),('a',line((c,-L-hem),(c,-L))),('up',line((c,-L),(0,-L))),('o',line((0,-L),(0,-L-hem)))],sc(hp_),part=2));P.append(Piece('hR',[('low',line((-c,-L-hem),(0,-L-hem))),('o',line((0,-L-hem),(0,-L))),('up',line((0,-L),(-c,-L))),('b',line((-c,-L),(-c,-L-hem)))],sc(hp_),part=2));S+=[('hL','up','fL','hemL',True),('hR','up','fR','hemR',True)]
            if zipto is not None and zipto!='btn':S.append(('hL','o','hR','o',True))
        P.append(Piece('hB',[('low',line((-c,-L-hem),(c,-L-hem))),('a',line((c,-L-hem),(c,-L))),('up',line((c,-L),(-c,-L))),('b',line((-c,-L),(-c,-L-hem)))],sc(bp_),part=2,flip=1));S.append(('hB','up','back','hem',True))
        if not split:S+=[('hF','a','hB','a',False),('hF','b','hB','b',False)]
        else:S+=[('hL','a','hB','a',False),('hR','b','hB','b',False)]
    lf=length(neckc(nf));lb=length(neckc(nb))
    if neck in('rib','high','stand','collar'):
        col=neck=='collar'
        def band(nm,lnk,front,dep,hh,h0=0,out=0.,flare=0.,down=False,part=3,lk=nk,tilt=0.):
            c=lnk*lk;return Piece(nm,[('low',line((0,0),(c,0))),('b',line((c,0),(c,hh))),('up',line((c,hh),(0,hh))),('a',line((0,hh),(0,0)))],neck_place(B,front,dep,nw,c,h0,out,flare,down,tilt),part=part,flip=bool(front)^down)
        if not split:
            P+=[band('nF',lf,True,nf,nh),band('nB',lb,False,nb,nh)];S+=[('nF','low','front','neck',False),('nB','low','back','neck',False),('nF','a','nB','a',False),('nF','b','nB','b',False)]
        else:
            lu=length(dict(nkL)['neckL']);hl=lu*nk;Fp=torso_place(B,W,Ad,True,wy=wy);Bp=torso_place(B,W,Ad,False,wy=wy);NF=neckc(nf);NB=neckc(nb)
            def nbase(front,t):
                "the neck hole in space: t runs from the left shoulder over the front (or the back) to the right shoulder"
                ln=lf if front else lb;q=at(NF if front else NB,np.clip(t/(ln*nk),0,1));X=(Fp if front else Bp)(q);o=X-np.array([0,0,B.zc(1.5 if g=='male' else 1.44)]);o[:,1]=0;o/=np.linalg.norm(o,axis=1,keepdims=True)+1e-9;return X,o
            def half(nm,sd,hh):
                sh_=0 if sd=='L' else lf*nk-hl
                def f(U):X,o=nbase(True,np.clip(U[:,0],0,hl)+sh_);return X+o*.002+np.stack([np.zeros(len(U)),U[:,1]/100,np.zeros(len(U))],1)
                return Piece(nm,[('low',line((0,0),(hl,0))),('b',line((hl,0),(hl,hh))),('up',line((hl,hh),(0,hh))),('a',line((0,hh),(0,0)))],f,part=3,flip=1)
            P+=[half('nL','L',nh),half('nR','R',nh),band('nB',lb,False,nb,nh)];S+=[('nL','low','fL','neckL',False),('nR','low','fR','neckR',False),('nB','low','back','neck',False),('nL','a','nB','a',False),('nR','b','nB','b',False)]
        if col: # the part that folds over: cut in a curve, so that its outer edge is long enough to lie on the shoulders
            fh=collar or 6;gg=cg
            if split:
                def fold(nm,sd,cc,tip_=2.6):
                    R0=fh/gg
                    def pol(s_,d):th=(np.asarray(s_,float)-cc/2)/R0;return np.stack([(R0+d)*np.sin(th),(R0+d)*np.cos(th)-R0],-1)
                    ex=(0,0) if sd=='B' else (0,tip_) if sd=='L' else (tip_,0);k=np.linspace(0,1,24)
                    pts=[('low',pol(k*cc,0*k)),('b',pol(cc+ex[1]*k,fh*k)),('up',pol(cc+ex[1]-k*(cc+ex[0]+ex[1]),fh+0*k)),('a',pol(-ex[0]*(1-k),fh*(1-k)))]
                    def f(U):
                        r=np.hypot(U[:,0],U[:,1]+R0);s_=np.arctan2(U[:,0],U[:,1]+R0)*R0+cc/2;d=np.maximum(r-R0,0);sh_=lf*nk-hl if sd=='R' else 0;X,o=nbase(sd!='B',np.clip(s_,0,cc)+sh_);fl=gg*.075/(fh/100);co=1/np.sqrt(1+fl*fl);tn=np.clip(s_-cc,-9,9)*(s_>cc)+np.clip(s_,-9,9)*(s_<0);dr=np.stack([o[:,2],0*o[:,0],-o[:,0]],1);dr=dr*np.where(sd=='B',1,1)
                        return X+np.stack([0*d,np.full(len(d),nh/100+.001),0*d],1)+o*(.009+d/100*fl*co)[:,None]-np.stack([0*d,d/100*co,0*d],1)
                    return Piece(nm,pts,f,part=4,flip=0 if sd!='B' else 1)
                P+=[fold('kL','L',hl),fold('kR','R',hl),fold('kB','B',lb*nk)];S+=[('kL','low','nL','up',True),('kR','low','nR','up',True),('kB','low','nB','up',True),('kL','a','kB','a',False),('kR','b','kB','b',False)]
    if roll:
        for sd in'LR':
            sg=1 if sd=='L' else -1;V=dict(nkL)['lapL'];V=at(V,np.linspace(0,1,60));t_=np.gradient(V,axis=0);t_/=np.linalg.norm(t_,axis=1,keepdims=True);n_=np.stack([-t_[:,1],t_[:,0]],1);u_=np.linspace(0,1,60);wd=np.interp(u_,[0,.10,.30,.60,.90,1],[roll*1.02,roll*1.06,roll*.94,roll*.62,roll*.16,.5]);O=V+n_*wd[:,None];O[:,1]=np.maximum(O[:,1],-1e9);top_=O[0]+np.array([.6,1.4]);O=np.vstack([top_,O[2:]])
            e=[('v',V*[sg,1]),('end',np.array([V[-1],O[-1]])*[sg,1]),('up',O[::-1]*[sg,1]),('nt',np.array([O[0],V[0]])*[sg,1])];Fq=torso_place(B,W,Ad,True,wy=wy)
            def lp(U,Fq=Fq):X=Fq(U);X[:,2]+=.007;return X
            P.append(Piece('l'+sd,e,lp,part=4,flip=False));S.append(('l'+sd,'v','f'+sd,'lap'+sd,sd=='R'))
    if hood:
        # two halves, sewn over the head and the back. it starts up, falls back, and lies on the shoulders
        c=(lf+lb)/2;hh=hood
        for sd in'LR':
            sg=1 if sd=='L' else -1;bk=np.vstack([curve((c,0),(c+3.5,6),(c+5,14),(c+3.5,hh*.72),n=18),curve((c+3.5,hh*.72),(c+1.5,hh*1.0),(c*.55,hh*1.06),(1.0,hh),n=18)[1:]]);fr_=lf/2
            def pl_(U,sg=sg,c=c,hh=hh,fr_=fr_):
                x=U[:,0];y=U[:,1];an=np.pi/2-np.clip(x/c,0,1.25)*np.pi;t=np.clip(y/hh,0,1.1);a=(nw/100+.004)*(1+.55*np.sin(np.pi*np.minimum(t,1)*.8));b=((.062 if B.g=='male' else .056)+.004)*(1+1.0*np.sin(np.pi*np.minimum(t,1)*.75));dep=np.interp(x,[0,fr_,c],[nf,0,nb]);top_=np.clip((t-.62)/.4,0,1);a=a*(1-top_**2*.97);Y=B.hps-dep/100*(1-t)+y/100*.92;zc=B.zc(1.5 if B.g=='male' else 1.44)-.02*t;return np.stack([sg*np.cos(an)*a,Y,zc+np.sin(an)*b],1)
            e=[('low',line((0,0),(fr_,0))),('low2',line((fr_,0),(c,0))),('bk',bk),('open',line((1.0,hh),(0,0)))]
            P.append(Piece('o'+sd,e,pl_,part=4,flip=sd=='R'))
        if split:S+=[('oL','low','fL','neckL',True),('oR','low','fR','neckR',False)]
        else:
            # the front of the neck is one line: it is cut in the middle for the two halves
            pf=[p for p in P if p.name=='front'][0];k_=[q for q,_ in pf.edges].index('neck');n0=pf.edges[k_][1];m_=len(n0)//2;pf.edges[k_:k_+1]=[('neckL',n0[:m_+1]),('neckR',n0[m_:])];S+=[('oL','low','front','neckL',True),('oR','low','front','neckR',False)]
        pb=[p for p in P if p.name=='back'][0];k_=[q for q,_ in pb.edges].index('neck');n0=pb.edges[k_][1];m_=len(n0)//2;pb.edges[k_:k_+1]=[('neckL',n0[:m_+1]),('neckR',n0[m_:])];S+=[('oL','low2','back','neckL',False),('oR','low2','back','neckR',True),('oL','bk','oR','bk',False)]
    if skirt_:
        Ls,th=skirt_
        for nm,fr in(('front',True),('back',False)):
            R0,e=ring(2*Wh,Ls,th);P.append(Piece('s'+nm[0].upper(),e,ring_place(B,fr,R0,th,2*Wh,B.hps-L/100),part=5,flip=not fr));S.append(('s'+nm[0].upper(),'waist',nm,'hem',True))
        S+=[('sF','sL','sB','sL',False),('sF','sR','sB','sR',False)]
    G=Garment(P,S,h=h,crease=[('kL','nL'),('kR','nR'),('kB','nB'),('kF','nF'),('lL','fL'),('lR','fR'),('lL','back'),('lR','back')]);G.cap=cap;return G
# the arms go down into the way people really stand, step by step, while the cloth hangs on them
def poseM(B,arm=24,elb=14,fwd=4,leg=0):
    "how every bone moves (4x4, from the resting pose)"
    n=len(B.ix);M=np.tile(np.eye(4),(n,1,1))
    def R(ax,deg):
        a=np.radians(deg);ax=np.asarray(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
    def ab(R_,p):T=np.eye(4);T[:3,:3]=R_;T[:3,3]=p-R_@p;return T
    for s,sg in(('L',1),('R',-1)):
        cl=ab(R([0,0,1],-sg*arm*.12),B.j(s+' Clavicle'));sh=B.j(s+' UpperArm');up=cl@ab(R([0,0,1],-sg*arm*.88)@R([1,0,0],-fwd),sh);el=B.j(s+' Forearm');ax=np.cross(B.j(s+' Hand')-el,[0,0,1.]);fo=up@ab(R(ax,elb),el)
        for k,i in B.ix.items():
            if k==s+' Clavicle':M[i]=cl
            elif k==s+' UpperArm':M[i]=up
            elif k.startswith(s+' Forearm') or k.startswith(s+' Hand') or k.startswith(s+' Finger'):M[i]=fo
    return M
def skinM(W,M):return np.einsum('ij,jkl->ikl',W,M)
def apply(T,v):return np.einsum('ikl,il->ik',T[:,:3,:3],v)+T[:,:3,3]
class Series:
    "the distance field of the body on its way from the resting pose to standing: only the boxes around the arms change"
    def __init__(s,B,n=26):
        import os
        s.n=n;s.o,s.g0=B.sdf;s.g0=s.g0.copy();s.B=B;f=f'/home/claude/work/v9/g9/ser_{B.g}.npz';h=sim.H;s.box=[]
        for sd in(1,-1):
            lo=np.array([.10,.72,-.24]);hi=np.array([.80,1.56,.36])
            if sd<0:lo[0],hi[0]=-hi[0],-lo[0]
            a=np.maximum(0,((lo-s.o)/h).astype(int));b=np.minimum(s.g0.shape,((hi-s.o)/h).astype(int));s.box.append((a,b))
        s.off=[];q=0
        for lo,hi in s.box:m=int(np.prod(hi-lo));s.off.append((q,q+m));q+=m
        if os.path.exists(f):s.D=np.load(f)['D'];return
        from scipy.spatial import cKDTree
        out=[];q=np.concatenate([B.f[:,[0,1,2]],B.f[:,[0,2,3]]]);w=B.W/B.W.sum(1,keepdims=True)
        for k in range(1,n+1):
            a=k/n;v=apply(skinM(w,poseM(B,24*a,14*a,4*a)),B.v);rng=np.random.default_rng(2);t=v[q];nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);ar=np.linalg.norm(nn,axis=1);vn=np.zeros_like(v)
            for c in range(3):np.add.at(vn,q[:,c],nn)
            vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-12;ok=(abs(t[:,:,0]).max(1)>.05)&(t[:,:,1].max(1)>.66);qq=q[ok];p=ar[ok]/ar[ok].sum();ti=rng.choice(len(qq),320000,p=p);u=rng.random((len(ti),2));sw=u.sum(1)>1;u[sw]=1-u[sw];wt=np.stack([1-u.sum(1),u[:,0],u[:,1]],1);P=(v[qq[ti]]*wt[:,:,None]).sum(1);N=(vn[qq[ti]]*wt[:,:,None]).sum(1);row=[]
            for (lo,hi) in s.box:
                X=np.stack(np.meshgrid(*[s.o[c]+h*np.arange(lo[c],hi[c]) for c in range(3)],indexing='ij'),-1);sh=X.shape[:3];sg=1 if s.o[0]+h*(lo[0]+hi[0])/2>0 else -1;m=P[:,0]*sg>0;T=cKDTree(P[m]);Pm=P[m];Nm=N[m]
                # rough first, so that only what is near gets the exact answer
                cs=X[::4,::4,::4];dc,ic=T.query(cs.reshape(-1,3),workers=2);sc=np.sign(((cs.reshape(-1,3)-Pm[ic])*Nm[ic]).sum(1))*np.minimum(dc,.05)
                up=lambda z:np.repeat(np.repeat(np.repeat(z.reshape(cs.shape[:3]),4,0),4,1),4,2)[:sh[0],:sh[1],:sh[2]];near=up(dc)<.058;g=up(sc).astype(np.float32);y=X[near];d,ii=T.query(y,distance_upper_bound=.05,workers=2);r=g[near];oo=np.isfinite(d);r[oo]=d[oo]*np.sign(((y[oo]-Pm[ii[oo]])*Nm[ii[oo]]).sum(1));r[~oo]=np.sign(r[~oo])*.05;g[near]=r;row.append(g.ravel())
            out.append(np.concatenate(row));print(k,end=' ',flush=True)
        s.D=np.round(np.stack(out)*20000).astype(np.int16);np.savez(f,D=s.D)
    def __len__(s):return s.n+1
    def __getitem__(s,k):
        if k==0:return s.o,s.g0
        g=s.g0.copy()
        for (lo,hi),(a,b) in zip(s.box,s.off):g[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]]=s.D[k-1][a:b].reshape(tuple(hi-lo))/20000.
        return s.o,g
def standing(B):M=poseM(B);return apply(skinM(B.W/B.W.sum(1,keepdims=True),M),B.v),M
def leg_place(B,s,front,pw,inner):
    "one leg piece: from the waist down around its own leg. x=0 is the crease line of the leg"
    sd=1 if s=='L' else -1;hip=B.j(s+' Thigh');kn=B.j(s+' Calf');an=B.j(s+' Foot')
    def f(U):
        x,y=U[:,0]/100*sd,U[:,1]/100;Y=B.waist+y;cx=np.interp(Y,[an[1],kn[1],hip[1],B.waist],[an[0],kn[0],hip[0]*1.02,hip[0]*1.0])*1.0;cz=np.interp(Y,[an[1],kn[1],hip[1],B.waist],[an[2]+.0,kn[2],B.zc(hip[1]),B.zc(B.waist)]);w=np.interp(-y*100,pw[0],pw[1])/100;q=np.clip(x/(w/2),-1.2,1.2);up=np.clip((Y-hip[1]+.06)/.10,0,1);r=np.maximum(w/2*.66,np.interp(Y,[0,kn[1],hip[1]],[.055,.075,.10]));rz=r*(1+.35*up);sg=1 if front else -1
        X=cx*sd*0+cx+np.sin(q*np.pi/2)*r*1.0;Z=cz+sg*np.cos(q*np.pi/2)*rz;return np.stack([X,Y,Z],1)
    return f
def pants(B,waist=None,hips=None,rise=27,inseam=72,thigh=None,knee=None,hemw=None,wb=4,wbk=1.0,cuff=0,cuffw=None,h=2.4,low=0,brise=4,flare=0):
    "trousers: four pieces and a waistband. all widths are half of the way around one leg or the waist, in cm"
    m=B.g=='male';B.waist=(1.03 if m else 1.055)-low/100;ws=waist or (42 if m else 36);hp=hips or (52 if m else 49);th=thigh or 32;kn=knee or 24;hm=hemw or 21;P=[];S=[];cr=-rise;L=rise+inseam
    # widths of a front and a back piece at the waist, hip, thigh, knee, hem. x=0 is the middle of the leg
    kl=B.waist-B.j('L Calf')[1];ky=-kl*100
    def piece(front,s):
        fw=(ws/4*1.0,hp/4+.6,th/2-1.2,kn/2-.6,hm/2-.6) if front else (ws/4*1.0+.3,hp/4+1.2,th/2+1.8,kn/2+.6,hm/2+.6);wy=0;cx=2.2 if front else 3.0
        # outside seam (x>0), inside seam (x<0)
        o_w=(fw[0]*2-(cx+0))-hp/4*.0;xo_w=hp/4*.5+ws/4*.52;xi_w=xo_w-ws/4*(1.0 if front else 1.04)-(0)
        xo_h=hp/4*.5+hp/4*.56;xi_h=xo_h-(hp/4+(.6 if front else 1.4));xi_c=-(th/2)*1.0-(-.8 if front else 1.6);xo_t=th/2*.98
        up=0 if front else brise*.5
        out_=np.vstack([curve((hm/2,-L),(kn/2+(hm-kn)*.10,(ky-L)/2),(kn/2,ky),n=16),curve((kn/2,ky),(xo_t*.98,ky*.62+cr*.38),(xo_t,cr+2),(xo_h,cr*.55),n=18)[1:],curve((xo_h,cr*.55),(xo_h-.2,cr*.3),(xo_w,0),n=8)[1:]])
        short=L<-ky+5
        if short:out_=np.vstack([curve((hm/2,-L),(hm/2+(xo_t-hm/2)*.6,(-L+cr)/2),(xo_t,cr+3),(xo_h,cr*.55),n=18),curve((xo_h,cr*.55),(xo_h-.2,cr*.3),(xo_w,0),n=8)[1:]])
        wst=line((xo_w,0),(xi_w,up));ri=curve((xi_w,up),(xi_w-.3,up*.4+cr*.35),(xi_h-.2,cr*.62),(xi_h+.2,cr*.96),(xi_c,cr),n=22);ins=np.vstack([curve((xi_c,cr),(xi_c+2.2,cr-9),(-kn/2-.4,ky*.75+cr*.25),(-kn/2,ky),n=18),curve((-kn/2,ky),(-kn/2-(hm-kn)*.10,(ky-L)/2),(-hm/2,-L),n=16)[1:]])
        if short:ins=curve((xi_c,cr),(xi_c+.9,cr-(L-rise)*.45),(-hm/2,-L),n=14)
        hem_=line((-hm/2,-L),(hm/2,-L));pw=([-1,0,rise*.5,rise,-ky,L],[ws/2*.98,ws/2*.98,hp/2*1.02,th,kn,hm]);n=('f' if front else 'b')+s
        if short:pw=([-1,0,rise*.5,rise,L],[ws/2*.98,ws/2*.98,hp/2*1.02,th,hm])
        e=[('hem',hem_),('out',out_),('waist',wst),('rise',ri),('ins',ins)];sd=1 if s=='L' else -1
        # the right leg is the mirror picture
        pl=leg_place(B,s,front,pw,None);fl=(not front)^(s=='R');return Piece(n,e,pl,part=0,flip=fl)
    for s in'LR':P+=[piece(True,s),piece(False,s)];S+=[('f'+s,'out','b'+s,'out',False),('f'+s,'ins','b'+s,'ins',False)]
    S+=[('fL','rise','fR','rise',False),('bL','rise','bR','rise',False)]
    if wb:
        c=ws/2*wbk
        def wp(front):
            sg=1 if front else -1
            def f(U):
                an=np.clip(U[:,0]/c,0,1)*np.pi;Y=B.waist+U[:,1]/100+(0 if front else brise*.5/100*0);a=B.xr(B.waist)+.012;b=B.zr(B.waist)+.012;return np.stack([np.cos(an)*a,Y,B.zc(B.waist)+sg*np.sin(an)*b],1)
            return f
        for nm,fr in(('wF',True),('wB',False)):
            P.append(Piece(nm,[('lL',line((0,0),(c/2,0))),('lR',line((c/2,0),(c,0))),('b',line((c,0),(c,wb))),('up',line((c,wb),(0,wb))),('a',line((0,wb),(0,0)))],wp(fr),part=2,flip=fr));k='f' if fr else 'b';S+=[(nm,'lL',k+'L','waist',False),(nm,'lR',k+'R','waist',True)]
        S+=[('wF','a','wB','a',False),('wF','b','wB','b',False)]
    if cuff:
        cw=cuffw or hm*.62
        for s in'LR':
            def cp(front,s=s):
                sg=1 if front else -1;an=B.j(s+' Foot');sd=1 if s=='L' else -1
                def f(U):
                    q=U[:,0]/(cw/2)*np.pi/2*sd;return np.stack([an[0]+np.sin(q)*.052,B.waist-L/100+U[:,1]/100,an[2]+sg*np.cos(q)*.06],1)
                return f
            for fr in(True,False):
                nm=('j' if fr else 'q')+s;P.append(Piece(nm,[('low',line((-cw/2,-cuff),(cw/2,-cuff))),('b',line((cw/2,-cuff),(cw/2,0))),('up',line((cw/2,0),(-cw/2,0))),('a',line((-cw/2,0),(-cw/2,-cuff)))],cp(fr),part=3,flip=(not fr)^(s=='R')));S.append((nm,'up',('f' if fr else 'b')+s,'hem',True))
            S+=[('j'+s,'a','q'+s,'a',False),('j'+s,'b','q'+s,'b',False)]
    return Garment(P,S,h=h)
def skirt(B,waist=None,L=45,hem=None,hips=None,wb=4,h=2.4,pleat=0,low=0,wbk=1.0,n=1):
    "a skirt: front, back and a waistband. hem = half of the way around at the bottom"
    m=B.g=='male';B.waist=(1.03 if m else 1.055)-low/100;ws=waist or (42 if m else 36);hp=hips or (54 if m else 51);hm=hem or 60;P=[];S=[];W2=ws/2*(1+pleat)
    def pc(front):
        w=W2/2;hh=hp/4*(1+pleat);e=[('hem',curve((-hm/2,-L+(hm-hp/2*(1+pleat))*.03),(0,-L-(hm-hp/2*(1+pleat))*.04),(hm/2,-L+(hm-hp/2*(1+pleat))*.03),n=24)),('sL',np.vstack([line((hm/2,-L+(hm-hp/2*(1+pleat))*.03),(hh,-20)),curve((hh,-20),(hh,-12),(w,0),n=8)[1:]])),('waist',line((w,0),(-w,0))),('sR',np.vstack([curve((-w,0),(-hh,-12),(-hh,-20),n=8),line((-hh,-20),(-hm/2,-L+(hm-hp/2*(1+pleat))*.03))[1:]]))];sg=1 if front else -1
        def f(U):
            x,y=U[:,0],U[:,1];ww=np.interp(-y,[0,20,L],[w,hh,hm/2]);q=np.clip(x/ww,-1.1,1.1)*np.pi/2;Y=B.waist+y/100;a=np.interp(-y,[0,20,L],[B.xr(B.waist)+.015,.20 if m else .195,max(.2,arc(hm*2/100)*.92)]);b=np.interp(-y,[0,20,L],[B.zr(B.waist)+.015,.15,max(.15,arc(hm*2/100)*.80)]);rip=1+(.05*np.cos(q*2*9) if pleat else 0)*np.clip(-y/20,0,1);return np.stack([np.sin(q)*a*rip,Y,B.zc(np.clip(Y,.85,1.1))+sg*np.cos(q)*b*rip],1)
        return Piece('front' if front else 'back',e,f,part=0,flip=not front)
    P+=[pc(True),pc(False)];S+=[('front','sL','back','sL',False),('front','sR','back','sR',False)]
    if wb:
        c=ws/2*wbk
        def wp(front):
            sg=1 if front else -1
            def f(U):
                an=np.clip(U[:,0]/c,0,1)*np.pi;a=B.xr(B.waist)+.012;b=B.zr(B.waist)+.012;return np.stack([np.cos(an)*a,B.waist+U[:,1]/100,B.zc(B.waist)+sg*np.sin(an)*b],1)
            return f
        for nm,fr in(('wF',True),('wB',False)):P.append(Piece(nm,[('low',line((0,0),(c,0))),('b',line((c,0),(c,wb))),('up',line((c,wb),(0,wb))),('a',line((0,wb),(0,0)))],wp(fr),part=2,flip=fr));S.append((nm,'low','front' if fr else 'back','waist',False))
        S+=[('wF','a','wB','a',False),('wF','b','wB','b',False)]
    return Garment(P,S,h=h)

def ring(c,L,th,n=40):
    "a piece of a ring: the inner edge is c long, L deep, opened by th degrees"
    t=np.radians(th);R0=c/t;a=np.linspace(-t/2,t/2,n);p=lambda r,a:np.stack([r*np.sin(a),R0-r*np.cos(a)],-1);k=np.linspace(0,1,12);return R0,[('waist',p(R0,a[::-1])),('sR',p(R0+L*k,np.full(12,-t/2))),('hem',p(R0+L,a)),('sL',p(R0+L*(1-k),np.full(12,t/2)))]
def ring_place(B,front,R0,th,c,y0,rip=7,rr=.06):
    t=np.radians(th)
    def f(U):
        r=np.hypot(U[:,0],R0-U[:,1]);a=np.arctan2(U[:,0],R0-U[:,1]);d=np.maximum(r-R0,0)/100;q=np.clip(a/(t/2),-1,1)*np.pi/2;Y0=y0;circ=(R0+d*100)*t*2/100;Y=Y0-d*.96;k=np.clip(d/.25,0,1);w=np.maximum(circ/2/np.pi*.93,0);bx=B.xr(np.clip(Y,.86,1.3))+.012;bz=B.zr(np.clip(Y,.86,1.3))+.012;ax=np.maximum(bx,w*1.06*k+bx*(1-k));az=np.maximum(bz,w*.92*k+bz*(1-k));m=1+rr*k*np.cos(2*rip*q);sg=1 if front else -1
        return np.stack([np.sin(q)*ax*m,Y,B.zc(np.clip(Y,.86,1.3))+sg*np.cos(q)*az*m],1)
    return f
def cskirt(B,waist=None,L=60,th=60,wb=4,h=2.4,low=0,rip=7,rr=.06):
    "a flared skirt cut from a ring, with a waistband"
    m=B.g=='male';B.waist=(1.03 if m else 1.055)-low/100;ws=waist or (42 if m else 36);P=[];S=[]
    for nm,fr in(('front',True),('back',False)):R0,e=ring(ws/2,L,th);P.append(Piece(nm,e,ring_place(B,fr,R0,th,ws/2,B.waist,rip,rr),part=0,flip=not fr))
    S+=[('front','sL','back','sL',False),('front','sR','back','sR',False)];c=ws/2
    for nm,fr in(('wF',True),('wB',False)):
        def f(U,sg=1 if fr else -1):an=np.clip(U[:,0]/c,0,1)*np.pi;a=B.xr(B.waist)+.012;b=B.zr(B.waist)+.012;return np.stack([np.cos(an)*a,B.waist+U[:,1]/100,B.zc(B.waist)+sg*np.sin(an)*b],1)
        P.append(Piece(nm,[('low',line((0,0),(c,0))),('b',line((c,0),(c,wb))),('up',line((c,wb),(0,wb))),('a',line((0,wb),(0,0)))],f,part=2,flip=fr));S.append((nm,'low','front' if fr else 'back','waist',False))
    S+=[('wF','a','wB','a',False),('wF','b','wB','b',False)];return Garment(P,S,h=h)
