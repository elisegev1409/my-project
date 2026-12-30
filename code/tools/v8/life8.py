# living poses: real recordings where there is one, and the rest built on top of a real recording of somebody standing,
# with weight that shifts, hands that travel in curves, wrists that turn and fingers that never stop moving a little
import sys;sys.path.insert(0,'/home/claude/work/v8/tools')
import cmu;from cmu import *
MV='/home/claude/work/v8/mv/';FPS=15
def use(g):
    cmu.B=body('12' if g=='m' else '8');cmu.MH=cmu.B['hip'];cmu.RESTF={x:m2q((cmu.B['G'][cmu.B['ix'][PARN[x]]].T@cmu.B['G'][cmu.B['ix'][x]])[None])[0] for x in MN if 'Finger' in x}
def cont(q):
    for t in range(1,len(q)):
        s=np.sign((q[t]*q[t-1]).sum(-1,keepdims=True));s[s==0]=1;q[t]*=s
    return q
def rec(name,a=0,b=None):
    d=np.load(MV+name+'.npz',allow_pickle=True);n=[str(x) for x in d['n']];i=[n.index(x) for x in MN];q=d['q'][:,i].astype(float);k=cmu.B['hip']/float(d['hip']);p=d['p'].astype(float)*k;i0=int(round(a*FPS));i1=len(q) if b is None else min(len(q),int(round(b*FPS))+1)
    q=q[i0:i1].copy();q/=np.linalg.norm(q,axis=-1,keepdims=True);return dict(q=cont(q),p=p[i0:i1].copy())
def center(c):
    m=c['p'].mean(0);c['p'][:,0]-=m[0];c['p'][:,2]-=m[2];return c
def resamp(c,n):
    # the same movement in n pictures
    ts=np.linspace(0,len(c['q'])-1.002,n);return warp(c,ts)
def swing(c,n,cyc=1):
    # there and back again, softly: so a short piece becomes a long living one
    u=.5-.5*np.cos(np.arange(n)/n*2*np.pi*cyc);return warp(c,u*(len(c['q'])-1.01))
def loop(c,n=12):
    # the end melts into the beginning. the result is n pictures shorter and goes round for ever
    N=len(c['q'])-n;w=np.linspace(0,1,n+1)[:-1];w=w*w*w*(w*(6*w-15)+10);q=c['q'][:N].copy();p=c['p'][:N].copy();q[:n]=slerp(c['q'][N:],c['q'][:n],w[:,None]*np.ones((1,len(MN))));p[:n]=c['p'][N:]*(1-w[:,None])+c['p'][:n]*w[:,None];return dict(q=cont(q),p=p)
def chain(cs,n=10):
    r=cs[0]
    for c in cs[1:]:
        w=np.linspace(0,1,n+2)[1:-1];w=w*w*(3-2*w);c=dict(q=c['q'].copy(),p=c['p'].copy());d=r['p'][-n:].mean(0)-c['p'][:n].mean(0);d[1]=0;c['p']+=d*np.linspace(1,1,len(c['p']))[:,None];q=slerp(r['q'][-n:],c['q'][:n],w[:,None]*np.ones((1,len(MN))));p=r['p'][-n:]*(1-w[:,None])+c['p'][:n]*w[:,None];r=dict(q=cont(np.concatenate([r['q'][:-n],q,c['q'][n:]])),p=np.concatenate([r['p'][:-n],p,c['p'][n:]]))
    return r
ARM=lambda s:[x for x in MN if x.startswith(s+' ') and any(k in x for k in('Clavicle','UpperArm','Forearm','Hand','Finger'))]
LEG=['Pelvis','Spine']+[x for x in MN if any(k in x for k in('Thigh','Calf','Foot','Toe'))]
def take(c,o,names,w=1.):
    n=min(len(c['q']),len(o['q']));c=cut(c,0,n);o=cut(o,0,n);c=dict(q=c['q'].copy(),p=c['p'].copy())
    # some parts of the body come from another recording
    for x in names:
        k=MN.index(x);c['q'][:,k]=slerp(c['q'][:,k],o['q'][:len(c['q']),k],np.broadcast_to(np.asarray(w,float),(len(c['q']),)))
    c['q']=cont(c['q']);return c
def plant(c,s,fade=6):
    # a foot that stands really stands
    G,X=fk(c['q'],c['p'],cmu.B);f=s+' Foot';v=np.linalg.norm(np.gradient(gauss(X[f],1.5),axis=0),axis=1)*FPS;low=X[f][:,1]<np.percentile(X[f][:,1],50)+.012;st=(v<.09)&low;N=len(st);out=X[f].copy();t=0
    while t<N:
        if not st[t]:t+=1;continue
        e=t
        while e<N and st[e]:e+=1
        if e-t>5:out[t:e]=np.median(X[f][t:e],0)
        t=e
    out=gauss(out,1.6);kn=X[s+' Calf']-(X[s+' Thigh']+X[f])/2;fw=np.einsum('tij,jk,k->ti',G['Pelvis'],cmu.B['G'][cmu.B['ix']['Pelvis']].T,np.array([0,0,1.]));bad=np.linalg.norm(kn,axis=1)<.03;kn[bad]=fw[bad];limb(c,s,False,out,kn,1.);return c
# ---- fingers. thumb, index, middle, ring, little: how much every joint bends
SH=dict(soft=[(.10,.20,.25),(.22,.34,.20),(.30,.42,.25),(.36,.50,.30),(.40,.52,.32)],flat=[(.0,.05,.05),(.05,.08,.05),(.05,.09,.05),(.06,.10,.06),(.08,.12,.07)],
 waist=[(-.10,.10,.10),(.30,.42,.25),(.36,.50,.30),(.40,.55,.32),(.40,.55,.32)],fist=[(.35,.55,.75),(1.25,1.65,1.05),(1.28,1.65,1.05),(1.3,1.65,1.05),(1.3,1.6,1.0)],
 pinch=[(.45,.40,.45),(.72,.85,.45),(.80,.95,.50),(.90,1.1,.60),(.95,1.15,.6)],fan=[(.18,.15,.10),(.02,.10,.05),(.16,.24,.14),(.28,.36,.22),(.34,.40,.26)],open=[(-.15,-.05,-.05),(-.05,.05,.03),(-.02,.06,.04),(.0,.08,.05),(.04,.10,.06)],
 half=[(.25,.35,.35),(.62,.80,.45),(.70,.88,.50),(.76,.92,.52),(.80,.92,.52)],pocket=[(.05,.05,.05),(.10,.15,.10),(.10,.15,.10),(.12,.16,.10),(.14,.18,.12)],point=[(.35,.5,.5),(.0,.05,.03),(1.2,1.5,1.0),(1.25,1.55,1.0),(1.25,1.5,1.0)],peace=[(.55,.6,.6),(.0,.05,.03),(.0,.05,.03),(1.25,1.55,1.0),(1.25,1.5,1.0)])
SPR=[0,.10,.02,-.05,-.13]
def fingers(c,s,A,spread=None,seed=0):
    # A: for every picture the bend of 5x3 joints. a little life of its own on top
    nt=len(c['q']);rng=np.random.RandomState(seed);t=np.arange(nt)/nt*2*np.pi
    for f in range(5):
        k1,k2=rng.randint(2,5),rng.randint(5,10);ph=rng.rand(4)*6.28;n1=np.sin(t*k1+ph[0])*.6+np.sin(t*k2+ph[1])*.4;n2=np.sin(t*k1+ph[0]-.5)*.6+np.sin(t*k2+ph[1]-.4)*.4
        for j,sfx in enumerate(('','1','2')):
            x=f'{s} Finger{f}{sfx}';k=MN.index(x);r=cmu.RESTF[x];a=A[:,f,j]+(n1 if j==0 else n2)*(.045 if f else .025)*(1.15 if f>2 else 1);R=q2m(r[None])@rav((0,0,1),a)
            if f and j==0:sp=SPR[f]*(spread if spread is not None else np.ones(nt)*.5);R=q2m(m2q(R))@rav((0,1,0),sp*(1 if s=='L' else -1)*SPS)
            if f==0 and j==0:R=R@rav((1,0,0),np.clip(A[:,0,0],0,.5)*(-1.2 if s=='L' else 1.2))
            c['q'][:,k]=m2q(R)
    c['q']=cont(c['q']);return c
SPS=1.
# ---- key poses. the numbers are where a hand is on a person of normal height, seen from the standing body
def eul(a):
    x,y,z=a;cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z);return np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
def mj(u):u=np.clip(u,0,1);return u*u*u*(u*(6*u-15)+10)
def track(keys,nt,get,delay=0.,over=0.):
    # keys: [(pose, seconds to get there, seconds to stay)]; gives for every picture which two keys and how far
    T=sum(k[1]+k[2] for k in keys);n=len(keys);A=np.zeros(nt,int);W=np.zeros(nt);ts=(np.arange(nt)/FPS-delay)%T;t0=0
    for i,(po,mv_,ho) in enumerate(keys):
        # the way to key i starts at t0
        m=(ts>=t0)&(ts<t0+mv_+ho);u=(ts[m]-t0)/max(mv_,1e-3);w=mj(u)
        if over:w=w+over*np.sin(np.clip((u-.72)/.9,0,1)*np.pi)*(u>.72)
        A[m]=i;W[m]=w;t0+=mv_+ho
    return A,W
def length(keys):return int(round(sum(k[1]+k[2] for k in keys)*FPS))
def keyed(base,keys,seed=1,body_=1.,dl=(0,.05,.10,.10,.18),over=.03,plantf=True):
    B=cmu.B;ix=B['ix'];nt=length(keys);c=base(nt) if callable(base) else resamp(base,nt);c=cut(c,0,nt) if len(c['q'])>=nt else resamp(c,nt);H=B['hip']/.93;P=[k[0] for k in keys];n=len(P);prev=lambda i:(i-1)%n
    def ch(k,dflt,delay,ov=0):
        A,W=track(keys,nt,None,delay,ov);V=np.array([p.get(k,dflt) for p in P],float);return V[(A-1)%n]*(1-W[:,None])+V[A]*W[:,None]
    rng=np.random.RandomState(seed);t=np.arange(nt)/nt*2*np.pi;ns=lambda a:a*(np.sin(t*rng.randint(1,3)+rng.rand()*6.28)*.6+np.sin(t*rng.randint(3,6)+rng.rand()*6.28)*.4)
    G0,X0=fk(c['q'],c['p'],B)
    # the body: hips first, then the back, then the head
    c['p']=c['p']+ch('hip',(0,0,0),dl[0],over)*H
    def E(x,ang,k=1.):
        G,_=fk(c['q'],c['p'],B);R=np.array([eul(a*k) for a in ang]);setw(c,G,x,R@G[x])
    E('Pelvis',ch('pel',(0,0,0),dl[0],over)+np.stack([ns(.008),ns(.02),ns(.008)],1)*body_);sp=ch('sp',(0,0,0),dl[1],over)+np.stack([ns(.012),ns(.025),ns(.012)],1)*body_;E('Spine1',sp,.5);E('Spine2',sp,.5);E('Head',ch('hd',(0,0,0),dl[2],over)+np.stack([ns(.02),ns(.05),ns(.02)],1)*body_)
    if any('clL' in p or 'clR' in p for p in P):
        for s in 'LR':E(s+' Clavicle',ch('cl'+s,(0,0,0),dl[1]))
    # the feet stand where they stand. a foot that goes somewhere else is lifted
    G,X=fk(c['q'],c['p'],B)
    for s,sg in(('L',1),('R',-1)):
        A,W=track(keys,nt,None,0);W=mj((W-.12)/.76) if len(P)>1 else W;V=np.array([p.get('f'+s,(sg*.09,.088,0,sg*.2,0,1)) for p in P],float);a,b=V[(A-1)%n],V[A];f=a*(1-W[:,None])+b*W[:,None];d=np.linalg.norm(a[:,:3]-b[:,:3],axis=1);f[:,1]+=np.minimum(.07,d*.42)*np.sin(np.clip(W,0,1)*np.pi)
        To=np.array([p.get('t'+s,(0,0,0)) for p in P],float);to=To[(A-1)%n]*(1-W[:,None])+To[A]*W[:,None];f[:,1]+=np.sin(np.maximum(0,to[:,0]))*.115
        tg=f[:,:3]*H;limb(c,s,False,tg,f[:,3:6],1.,keep=False);G2,_=fk(c['q'],c['p'],B);yw=np.arctan2(f[:,3],f[:,5])*.55;R=np.array([rotY(y+o[1])@eul((o[0],0,o[2])) for y,o in zip(yw,to)])@B['G'][ix[s+' Foot']];setw(c,G2,s+' Foot',R);G3,_=fk(c['q'],c['p'],B);bend=np.array([eul((-max(0,o[0])*.8,0,0)) for o in to]);setw(c,G3,s+' Toe0',np.array([rotY(y+o[1]) for y,o in zip(yw,to)])@B['G'][ix[s+' Toe0']])
    # the hands: every key says to which part of the body the place belongs, so a hand on the hip stays on the hip
    fb=cont(c['q'].copy())
    for s,sg in(('L',1),('R',-1)):
        if not any('h'+s in p for p in P):continue
        A,W=track(keys,nt,None,dl[3],over);Ao,Wo=track(keys,nt,None,dl[4],over*1.5);G,X=fk(c['q'],c['p'],B);free=X[s+' Hand'];q0=c['q'].copy()
        def place(p):
            if 'h'+s not in p:return free,np.tile((sg*.6,-.4,-.7),(nt,1)).astype(float),np.zeros(nt)
            h=np.array(p['h'+s],float);an=p.get('a'+s,'Pelvis');R=G[an]@B['G'][ix[an]].T;x0=B['P'][ix[an]];tg=X[an]+np.einsum('tij,j->ti',R,h[:3]*H-x0);sh=.006 if an!='free' else .02;tg=tg+np.stack([ns(sh),ns(sh),ns(sh)],1)*p.get('n'+s,1);return tg,np.einsum('tij,j->ti',R if an!='Pelvis' else np.repeat(np.eye(3)[None],nt,0),h[3:6] if len(h)>3 else np.array([sg*.6,-.5,-.6])),np.ones(nt)
        L=[place(p) for p in P];i0=(A-1)%n;r=np.arange(nt);pa=np.array([l[0] for l in L]);po=np.array([l[1] for l in L]);on=np.array([l[2] for l in L]);a,b=pa[i0,r],pa[A,r];w=W[:,None];tg=a*(1-w)+b*w;d=np.linalg.norm(b-a,axis=1);mid=(a+b)/2-X['Spine2'];out=mid*np.array([1,0,1]);out/=np.maximum(np.linalg.norm(out,axis=1,keepdims=True),1e-6);arc=np.sin(np.clip(W,0,1)*np.pi)*np.clip(d-.06,0,.5)*.34;tg=tg+out*arc[:,None];pol=po[i0,r]*(1-w)+po[A,r]*w;onw=on[i0,r]*(1-W)+on[A,r]*W
        limb(c,s,True,tg,pol,np.clip(onw,0,1),keep=False)
        # how the hand lies: along x, palm towards y
        G,_=fk(c['q'],c['p'],B)
        def lie(p):
            o=p.get('o'+s)
            if o is None:return m2q(G[s+' Hand'])
            an=p.get('a'+s,'Pelvis');R=G[an]@B['G'][ix[an]].T;x=np.array(o[:3],float);y=np.array(o[3:6],float);x/=np.linalg.norm(x);y=y-(y@x)*x;y/=np.linalg.norm(y);return m2q(R@np.stack([x,y,np.cross(x,y)],-1))
        Q=np.array([lie(p) for p in P]);qh=slerp(Q[(Ao-1)%n,r],Q[Ao,r],np.clip(Wo,0,1.1));wr=q2m(qh)
        # a wrist can bend about 65 degrees, and the forearm takes a part of the turning
        fx=G[s+' Forearm'][:,:,0];hx=wr[:,:,0];cs=(fx*hx).sum(1);an_=np.arccos(np.clip(cs,-1,1));lim=1.15;ex=np.clip((an_-lim)/np.maximum(an_,1e-6),0,1);full=np.array([frm(h,f) for h,f in zip(hx,fx)]);wr=q2m(slerp(m2q(wr),m2q(full@wr),ex))
        setw(c,G,s+' Hand',wr);c['q']=cont(c['q']);rollarm(c,s,wr);wb=np.degrees(an_.max());
        if wb>80:print('   wrist',s,round(float(wb)))
    for s,sg in(('L',1),('R',-1)):
        sh=[p.get('g'+s) for p in P]
        if not any(sh):continue
        A,W=track(keys,nt,None,dl[4],0);V=np.array([SH[x or 'soft'] for x in sh]);J=V[(A-1)%n]*(1-W[:,None,None])+V[A]*W[:,None,None];spv=np.array([p.get('s'+s,.5) for p in P]);fingers(c,s,J,spv[(A-1)%n]*(1-W)+spv[A]*W,seed+(3 if s=='L' else 7))
    c['q']=cont(c['q']);return c
def rollarm(c,s,wr):
    # turning of the hand around the forearm is shared with the forearm, like in a real arm
    B=cmu.B;ix=B['ix'];G,_=fk(c['q'],c['p'],B);fa=G[s+' Forearm'];rel0=B['G'][ix[s+' Forearm']].T@B['G'][ix[s+' Hand']];still=fa@rel0;D=np.swapaxes(still,-1,-2)@wr;q=m2q(D);ax=np.array([1.,0,0]);tw=2*np.arctan2(q[:,0],q[:,3]);tw=(tw+np.pi)%(2*np.pi)-np.pi;tw=np.unwrap(tw);tw=np.clip(tw,-2.6,2.6);R=rav((1,0,0),tw*.55);setw(c,G,s+' Forearm',fa@R);G2,_=fk(c['q'],c['p'],B);setw(c,G2,s+' Hand',wr)
