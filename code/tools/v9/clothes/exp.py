# from the sewn cloth to a small file for the app: bones, light, folds, seams, stitches, zips and buttons
import sys;sys.path.insert(0,'/home/claude/work/v9/g9')
import numpy as np,json,base64,zlib,pickle,cv2,os,time
from numba import njit
from scipy.spatial import cKDTree
from scipy import ndimage,sparse
from scipy.sparse.csgraph import dijkstra
import gar,sim,garms
OUT='/home/claude/work/v9/app/wear3/';D='/home/claude/work/v9/g9/out/'
SC=15000.
def nrm(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def vnorm(x,f):
    n=np.cross(x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]]);o=np.zeros_like(x)
    for k in range(3):np.add.at(o,f[:,k],n)
    return nrm(o)
# ---------- which bones move it
def weights(B,PV,x,w,PI,pieces,kind,fw):
    ix=B.ix;W=B.W/B.W.sum(1,keepdims=True);nm=list(ix);col=lambda f:[ix[k] for k in nm if f(k)];n=len(x)
    armb={s:col(lambda k:k.startswith(s+' ') and any(q in k for q in('UpperArm','Forearm','Hand','Finger'))) for s in'LR'};arm={s:W[:,armb[s]].sum(1) for s in'LR'};legb={s:col(lambda k:k.startswith(s+' ') and any(q in k for q in('Thigh','Calf','Foot','Toe'))) for s in'LR'};leg={s:W[:,legb[s]].sum(1) for s in'LR'}
    tors=['Pelvis','Spine','Spine1','Spine2','Neck','L Clavicle','R Clavicle']+[s+' '+k for s in'LR' for k in('UpperArm','Forearm','Thigh','Calf')];tors=[ix[k] for k in tors if k in ix];rest=1-W[:,tors].sum(1);V2=W.copy()
    # hands move with the forearm, feet with the lower leg, the face with the neck
    for s in'LR':
        hb=col(lambda k:k.startswith(s+' ') and ('Hand' in k or 'Finger' in k));V2[:,ix[s+' Forearm']]+=V2[:,hb].sum(1);V2[:,hb]=0;fb=col(lambda k:k.startswith(s+' ') and ('Foot' in k or 'Toe' in k));V2[:,ix[s+' Calf']]+=V2[:,fb].sum(1);V2[:,fb]=0
    ot=[i for i in range(len(nm)) if i not in tors];V2[:,ix['Neck']]+=V2[:,ot].sum(1);V2[:,ot]=0
    head=W[:,[i for i in range(len(nm)) if i not in tors and not any(q in nm[i] for q in('Hand','Finger','Foot','Toe'))]].sum(1)
    grp=np.zeros(n,int);bot=kind in garms.BOTS;sk=kind in('mini','midi')
    for i,p in enumerate(pieces):
        nmn=p[0];m=np.unique(w[PI==i]);g_=0
        if bot and not sk and len(nmn)==2 and nmn[1] in'LR' and nmn[0] in'fbjq':g_=3+'LR'.index(nmn[1])
        elif not bot and nmn[0] in'sc' and len(nmn)==2 and nmn[1] in'LR':g_=1+'LR'.index(nmn[1])
        grp[m]=np.where(grp[m]==0,g_,grp[m])
    A=np.maximum(arm['L'],arm['R']);out=np.zeros((n,len(nm)))
    for g_ in range(5):
        m=grp==g_
        if not m.any():continue
        c=(A<.62)&(head<.4) if g_==0 else (arm['LR'[g_-1]]>.12) if g_<3 else ((leg['LR'[g_-3]]>.02)&(PV[:,0]*(1 if g_==3 else -1)>-.004)|(A<.1)&(PV[:,1]>.93)&(PV[:,1]<1.2)&(PV[:,0]*(1 if g_==3 else -1)>-.004))
        ci=np.where(c)[0];d,i=cKDTree(PV[ci]).query(x[m],k=8);q=1/(d+.004)**2;q/=q.sum(1,keepdims=True);out[m]=np.einsum('ij,ijk->ik',q,V2[ci[i]])
    # skirts hang between both legs
    if sk or kind in('adress','kdress','maxi','coat','kurta'):
        hy=B.j('L Thigh')[1];y=x[:,1];z=(grp==0)&(y<hy+.10)
        k=np.clip((hy+.06-y)/.34,0,1);k=k*k*(3-2*k)*{'kdress':.78,'mini':.62}.get(kind,.50);zc=x[(y<hy)&(y>hy-.15),2].mean();l=.5+.5*x[:,0]/np.sqrt(x[:,0]**2+(x[:,2]-zc)**2+.0009);o=np.zeros_like(out);o[:,ix['Pelvis']]=1-k;o[:,ix['L Thigh']]=k*l;o[:,ix['R Thigh']]=k*(1-l);bl=np.clip((hy+.10-y)/.08,0,1)[:,None]*z[:,None];out=out*(1-bl)+o*bl
    # the neck of a garment stays on the shoulders
    nk=ix['Neck'];lim=.55 if kind=='turtle' else .30;ov=np.maximum(0,out[:,nk]-lim);out[:,nk]-=ov;out[:,ix['Spine2']]+=ov
    e=np.concatenate([fw[:,[0,1]],fw[:,[1,2]],fw[:,[2,0]]]);e=np.concatenate([e,e[:,::-1]]);M=sparse.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)).tocsr();M.data[:]=1;M=sparse.diags(1/np.maximum(np.asarray(M.sum(1)).ravel(),1))@M
    for _ in range(30 if kind in('tee','tank','under','leggings','jeans','chino') else 46):out=.4*out+.6*(M@out)
    return out/out.sum(1,keepdims=True)
def top4(W):
    i=np.argsort(-W,1)[:,:4];q=np.take_along_axis(W,i,1);q=np.maximum(q,0);q/=q.sum(1,keepdims=True);b=np.floor(q*255+.5).astype(int);b[:,0]+=255-b.sum(1);i=np.where(b>0,i,0);return i,b
# ---------- flat pieces onto one sheet
def pack(boxes,mg=1.0):
    "boxes: list of (w,h) in cm. gives where each one lies, and the side of the square"
    a=sum((w+2*mg)*(h+2*mg) for w,h in boxes);S=np.sqrt(a)*1.0;od=sorted(range(len(boxes)),key=lambda i:-boxes[i][1])
    while True:
        # skyline
        sky=[(0.,0.,S)];pos={};ok=True
        for i in od:
            w,h=boxes[i][0]+2*mg,boxes[i][1]+2*mg;best=None
            for k in range(len(sky)):
                x0=sky[k][0]
                if x0+w>S+1e-6:continue
                y=0;r=x0+w
                for (sx,sy,sw) in sky:
                    if sx<r-1e-9 and sx+sw>x0+1e-9:y=max(y,sy)
                if y+h<=S+1e-6 and (best is None or y+h<best[0] or (y+h==best[0] and x0<best[1])):best=(y+h,x0,y)
            if best is None:ok=False;break
            t,x0,y=best;pos[i]=(x0+mg,y+mg);n=[]
            for (sx,sy,sw) in sky:
                a_,b_=sx,sx+sw
                if b_<=x0 or a_>=x0+w:n.append((sx,sy,sw));continue
                if a_<x0:n.append((a_,sy,x0-a_))
                if b_>x0+w:n.append((x0+w,sy,b_-x0-w))
            n.append((x0,t,w));sky=sorted(n)
        if ok:return [pos[i] for i in range(len(boxes))],S
        S*=1.02
@njit(cache=True)
def raster(uv,f,Q,tid,bc):
    for t in range(f.shape[0]):
        a,b,c=f[t];ax,ay,bx,by,cx,cy=uv[a,0],uv[a,1],uv[b,0],uv[b,1],uv[c,0],uv[c,1];d=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
        if abs(d)<1e-12:continue
        for y in range(max(0,int(min(ay,by,cy)-.5)),min(Q-1,int(max(ay,by,cy)+.5))+1):
            for x in range(max(0,int(min(ax,bx,cx)-.5)),min(Q-1,int(max(ax,bx,cx)+.5))+1):
                px=x+.5;py=y+.5;v=((px-ax)*(cy-ay)-(py-ay)*(cx-ax))/d;w=((bx-ax)*(py-ay)-(by-ay)*(px-ax))/d;u=1-v-w
                if u>=-.02 and v>=-.02 and w>=-.02:tid[y,x]=t;bc[y,x,0]=u;bc[y,x,1]=v;bc[y,x,2]=w
@njit(cache=True)
def pdist(d,s,p,r,o):
    "distance of every pixel to a line, and how far along the line it is"
    L=0.
    for i in range(p.shape[0]-1):
        x0,y0,x1,y1=p[i,0],p[i,1],p[i+1,0],p[i+1,1];l=((x1-x0)**2+(y1-y0)**2)**.5
        if l<1e-9:continue
        for y in range(max(0,int(min(y0,y1)-r)),min(d.shape[0]-1,int(max(y0,y1)+r))+1):
            for x in range(max(0,int(min(x0,x1)-r)),min(d.shape[1]-1,int(max(x0,x1)+r))+1):
                px=x+.5-x0;py=y+.5-y0;t=(px*(x1-x0)+py*(y1-y0))/(l*l);t=min(1.,max(0.,t));q=((px-t*(x1-x0))**2+(py-t*(y1-y0))**2)**.5
                if q<d[y,x]:d[y,x]=q;s[y,x]=L+t*l+o
        L+=l
def noise(Q,lam,seed,ani=(1,1)):
    r=np.random.default_rng(seed).standard_normal((Q,Q)).astype(np.float32);g=ndimage.gaussian_filter(r,(lam*ani[1]/2.6,lam*ani[0]/2.6),mode='wrap');return g/g.std()
class Sheet:
    "one sheet of paper with all the pieces, where height and stitches are drawn on. everything in centimeters of the piece"
    def __init__(s,Q,S,off,pid,names):s.Q=Q;s.S=S;s.px=Q/S;s.off=off;s.pid=pid;s.names=names;s.h=np.zeros((Q,Q),np.float32);s.st=np.full((Q,Q),99.,np.float32);s.R={}
    def P(s,p,pts):return (np.asarray(pts,float)+s.off[s.names.index(p)])*s.px
    def m(s,p):return s.pid==s.names.index(p)
    def dist(s,p,pts,r=3.):
        d=np.full((s.Q,s.Q),9e3);a=np.zeros((s.Q,s.Q));pdist(d,a,s.P(p,pts),r*s.px+2,0.);d/=s.px;a/=s.px;d[~s.m(p)]=99;return d,a
    def stitch(s,p,pts):d,_=s.dist(p,pts,1.);s.st=np.minimum(s.st,d)
    def ridge(s,p,pts,h,w):d,_=s.dist(p,pts,w*3);s.h+=h*np.exp(-(d/w)**2)
    def pucker(s,p,pts,a=.035,w=.9,lam=1.3,seed=1):
        d,q=s.dist(p,pts,w*3);t=np.interp(q,np.arange(0,400,.1),s.wave(lam,seed));s.h+=a*t*np.exp(-d/w)*(d<w*3)
    def wave(s,lam,seed):
        k=(lam,seed)
        if k not in s.R:r=np.random.default_rng(seed).standard_normal(4000);g=ndimage.gaussian_filter1d(r,lam*10/2.6);s.R[k]=g/g.std()
        return s.R[k]
    def poly(s,p,pts):
        im=np.zeros((s.Q*2,s.Q*2),np.uint8);cv2.fillPoly(im,[np.round(s.P(p,pts)*2*16).astype(np.int32)],255,shift=4);return cv2.resize(im,(s.Q,s.Q),interpolation=cv2.INTER_AREA).astype(np.float32)/255*s.m(p)
    def patch(s,p,pts,h=.10,inset=.25,dbl=0,open_=None,flap=None):
        "a pocket that is sewn on"
        pts=np.asarray(pts,float);q=np.vstack([pts,pts[:1]]);k=s.poly(p,pts);d,_=s.dist(p,q,1.5);s.h+=h*k*np.clip(d/.18+.35,0,1);c=pts.mean(0);e=pts+(c-pts)/np.linalg.norm(c-pts,axis=1,keepdims=True)*inset*1.35;s.stitch(p,np.vstack([e,e[:1]]) if open_ is None else e)
        if dbl:e=pts+(c-pts)/np.linalg.norm(c-pts,axis=1,keepdims=True)*(inset+.55)*1.35;s.stitch(p,np.vstack([e,e[:1]]) if open_ is None else e)
def worn(sh,kind,names,part,k=1.):
    "the soft creases that wearing leaves: from the armpit across the chest, rings around the elbow, across the lap, more where cloth has to give way"
    c=CR.get(kind,.03)
    if kind in('puffer','leggings','kdress','knit','turtle') or not c:return
    bot=kind in garms.BOTS;rng=np.random.default_rng(sum(map(ord,kind))*7+3);px=sh.px;ln={'wind':1.3,'shirt':1.25,'blouse':1.2,'kurta':1.25,'bomber':1.2,'cargo':1.2,'camp':1.1}.get(kind,1.)
    for i,p in enumerate(names):
        if part[i] in(2,3,4) or p[0] in 'wckjqhnlo':continue
        m=sh.pid==i
        if not m.any():continue
        yy,xx=np.where(m);lo=np.array([xx.min(),yy.min()])/px-sh.off[i];hi=np.array([xx.max(),yy.max()])/px-sh.off[i];W,Hh=hi-lo;ar=m.sum()/px/px;n=int(ar/ (26 if not bot else 34)*ln);slv=p in('sL','sR');leg=bot and p[0] in'fb' and len(p)==2
        for q in range(n):
            t=rng.random();x=lo[0]+W*rng.random();y=lo[1]+Hh*rng.random()
            if slv:
                # more of them at the elbow, and they run around the arm
                y=lo[1]+Hh*np.clip(rng.normal(.47,.17) if t<.62 and Hh>34 else rng.random(),.02,.98);an=rng.normal(0,.35)+(.5 if x>(lo[0]+hi[0])/2 else -.5)*rng.random()
            elif leg:
                y=hi[1]-Hh*np.clip(rng.normal(.24,.07) if t<.40 else rng.normal(.60,.06) if t<.68 else rng.random()*.98 if t<.85 else rng.uniform(.90,.99),.02,.98);an=rng.normal(0,.30)+(.45 if y>hi[1]-Hh*.34 else 0)*np.sign((lo[0]+hi[0])/2-x)*(-1)
            else:
                # from the armpit down to the middle
                cx=(lo[0]+hi[0])/2;sd=np.sign(x-cx) or 1;r=(y-lo[1])/Hh;an=sd*rng.normal(.95 if r>.55 else .55,.30) if t<.7 else rng.normal(0,.25)
                if kind in('maxi','midi','adress','coat') and r<.6:an=rng.normal(1.45,.10)
            L=np.clip(rng.lognormal(2.05,.42),3.5,22)*(.8 if slv else 1);w=rng.uniform(.38,1.05)*(1.25 if kind in('hoodie','ziphood','jogger','coat','blazer') else 1);h=c*rng.uniform(.9,2.6)*(1 if rng.random()<.68 else -1)*k;d=np.array([np.cos(an),np.sin(an)]);nn=np.array([-d[1],d[0]]);b=rng.normal(0,.16)*L;pt=sim.curve((x,y)-d*L/2,(x,y)+nn*b,(x,y)+d*L/2,n=14);dd,aa=sh.dist(p,pt,w*3.2);near=dd<w*3.2
            if not near.any():continue
            tp=np.sin(np.clip(aa/L,0,1)*np.pi)**1.2;e=(np.exp(-(dd/w)**2)-.42*np.exp(-((dd-1.7*w)/w)**2))*tp;sh.h+=np.where(near,h*e,0)
def inset(pts,d,side=1):
    "a line next to a line"
    p=np.asarray(pts,float);t=np.gradient(p,axis=0);t=nrm(t);n=np.stack([-t[:,1],t[:,0]],1);return p+n*d*side
def rs(p,n=80):return sim.at(np.asarray(p,float),np.linspace(0,1,n))
# ---------- what is sewn on every kind of clothes: pockets, stitches, zips. sizes in centimeters
THICK=dict(jersey=.13,heavy=.18,fleece=.32,denim=.22,canvas=.2,nylon=.13,satin=.12,leather=.24,wool=.30,poplin=.12,knit=.34,rib=.3,stiff=.24,crepe=.12,padded=1.0,gym=.12)
CR=dict(tee=.022,boxy=.026,crop=.02,long=.026,knit=.016,turtle=.016,hoodie=.022,ziphood=.022,track=.026,wind=.045,bomber=.05,trucker=.035,puffer=.03,leather=.04,blazer=.014,coat=.014,shirt=.042,camp=.032,polo=.02,tank=.02,blouse=.036,kurta=.04,kdress=.014,adress=.026,maxi=.03,jeans=.034,wide=.032,cargo=.042,jogger=.022,chino=.026,shorts=.034,bshorts=.034,mini=.022,midi=.026,leggings=.012,under=.02)
def details(kind,g,sh,E,sew,X):
    M=g=='male';k=1 if M else .88;has=lambda p,e=None:p in sh.names and (e is None or (p,e) in E);poly={p:np.vstack([q for (a,e),q in E.items() if a==p]) for p in sh.names}
    def ins(p,e,d):
        L=rs(E[(p,e)] if isinstance(e,str) else e);a=inset(L,d,1);m=len(L)//2;return a if sim.inside(a[m:m+1],poly[p])[0] else inset(L,d,-1)
    soft=kind in('knit','turtle','kdress');flat=kind in('tee','boxy','crop','long','under','tank','hoodie','ziphood','track','jogger','leggings','bshorts');den=kind in('jeans','wide','shorts','trucker','cargo','mini');pk=.05 if den else .035 if kind in('shirt','camp','kurta','blouse','wind','bomber','adress','maxi','midi') else .02
    for a,ea,b,eb,fl in sew:
        if a[0]=='k' and b[0]=='n' or a[0]=='l' or ea[:3] in('ope','zip','btn') or ea=='o':continue
        for p,e in((a,ea),(b,eb)):
            q=rs(E[(p,e)],160);sh.ridge(p,q,-.075 if not soft else -.05,.16)
            sh.pucker(p,q,pk*(1.7 if eb in('hem',) and kind in('blouse','jogger','maxi','midi') or ea=='waist' and kind in('maxi','adress') else 1),1.0 if not soft else 1.4,1.1 if not soft else 1.8,seed=hash((p,e))%97)
            if not soft and p[0] not in 'cjqnw' and p not in('hF','hB','hL','hR'):sh.ridge(p,ins(p,e,.55),.035,.35)
    def hem(p,e,d,dbl=0,h=.06):
        if not has(p,e):return
        q=rs(E[(p,e)],160);dd,_=sh.dist(p,q,d+1);sh.h+=h*np.clip((d-dd)/.12+.5,0,1)*(dd<d+1);sh.stitch(p,ins(p,e,d-.15));dbl and sh.stitch(p,ins(p,e,d-.15-.6));sh.pucker(p,ins(p,e,d),.035,1.0,.9,seed=5)
    def btns(p,pts,r,part=7,lift=.18):
        for q in pts:X.disc(p,q,r,lift,part)
    def cover(p,e,d=.3):
        if has(p,e):sh.stitch(p,ins(p,e,d))
    yh=lambda p,e='hem':E[(p,e)][:,1].min()
    F=[p for p in('front','fL','fR') if has(p)];top_=kind in garms.TOPS+garms.DRESS+['under']
    if kind in('tee','boxy','crop','long','under','tank','polo','camp'):
        for p in('front','back'):hem(p,'hem',2.2,1)
        for p,e in(('fL','hemL'),('fR','hemR')):hem(p,e,2.2 if kind=='polo' else 1.2,kind=='polo')
        for p in('sL','sR'):
            if not has('c'+p[1]):hem(p,'hem',2.2,1)
        for p in('front','back'):cover(p,'neck')
        if kind=='tank':
            for p in('front','back'):
                for e in('armL','armR'):hem(p,e,1.0,0)
    if kind in('hoodie','ziphood','track'):
        for p in['front','back','fL','fR']:
            for e in('armL','armR','shL','shR','hem','hemL','hemR'):cover(p,e,.35)
    if kind=='hoodie':
        y=yh('front');w=16.5*k;sh.patch('front',[(-w,y+.2),(-w,y+7.5*k),(-w*.66,y+21*k),(w*.66,y+21*k),(w,y+7.5*k),(w,y+.2)],.20,.45,1);X.cords('front',3.4*k,E[('front','neckL')],22*k)
    if kind=='ziphood':
        for p,s in(('fL',1),('fR',-1)):y=yh(p,'hemL' if s>0 else 'hemR');w=16*k;sh.patch(p,[(s*.8,y+.2),(s*w,y+.2),(s*w,y+7.5*k),(s*w*.66,y+20*k),(s*.8,y+20*k)],.20,.45,1)
        X.cords('fL',2.4*k,E[('fL','neckL')],20*k,'fR')
    if kind in('ziphood','bomber','leather','track','wind','puffer'):
        met={'ziphood':6,'bomber':6,'leather':6,'track':6,'wind':6,'puffer':6}[kind]
        for p,s in(('fL',1),('fR',-1)):
            q='L' if s>0 else 'R'
            if kind in('track','wind','puffer') or kind=='ziphood':
                e='open'+q if kind!='ziphood' else 'zip'+q;cover(p,e,.75);sh.ridge(p,ins(p,e,.55),.05,.2)
            if kind in('ziphood','bomber','leather'):cover(p,'open'+q,.8);X.zip_open(p,E[(p,'open'+q)],s)
        if kind=='ziphood':X.zip_closed('fL',E[('fL','zipL')],pull=1)
        if kind in('track','wind','puffer'):X.zip_closed('fL',E[('fL','openL')],pull=1)
        if has('hL') and kind in('bomber',):X.zip_open('hL',E[('hL','o')],1);X.zip_open('hR',E[('hR','o')],-1)
        if has('hL') and kind in('ziphood','track','wind','puffer'):X.zip_closed('hL',E[('hL','o')],pull=0)
    def welt(p,a,b,w=1.0,zipd=0):
        a,b=np.array(a,float),np.array(b,float);d=nrm((b-a)[None])[0];n=np.array([-d[1],d[0]])*w/2;q=np.array([a+n,b+n,b-n,a-n]);sh.h+=.10*sh.poly(p,q);sh.ridge(p,rs([a+n,b+n]),-.09,.14);sh.ridge(p,rs([a-n,b-n]),-.05,.14);r=np.array([a+n*1.7-d*.35,b+n*1.7+d*.35,b-n*1.7+d*.35,a-n*1.7-d*.35,a+n*1.7-d*.35]);sh.stitch(p,rs(r,120));sh.pucker(p,rs([a,b]),.05,1.6,1.1,seed=9)
    if kind in('track','wind','bomber','leather','puffer'):
        for p,s in(('fL',1),('fR',-1)):y=yh(p,'hemL' if s>0 else 'hemR');welt(p,(s*17*k,y+(6 if kind!='wind' else 9)*k),(s*11.5*k,y+20*k),1.3 if kind!='leather' else .9)
    if kind=='bomber':sh.patch('sL',[(-4,-14*k),(4,-14*k),(4,-26*k),(-4,-26*k)],.10,.3)
    if kind=='wind':
        for p,s in(('fL',1),('fR',-1)):
            q=rs([(s*.4,-19*k),(s*14*k,-21*k),(s*27*k,-22*k)]);sh.ridge(p,q,-.08,.16);sh.stitch(p,inset(q,.35,1));sh.ridge(p,inset(q,.5,-1),.05,.3)
        q=rs([(-28*k,-20*k),(0,-18*k),(28*k,-20*k)]);sh.ridge('back',q,-.08,.16);sh.stitch('back',inset(q,.35,1))
    if kind=='leather':
        for p,s in(('fL',1),('fR',-1)):q=rs([(s*(9+.5),-1.5),(s*10.5*k,-22*k),(s*12.5*k,-60*k)]);sh.ridge(p,q,-.08,.16);sh.stitch(p,inset(q,.3,1));sh.stitch(p,inset(q,.3,-1))
        for p in('sL','sR'):hem(p,'hem',2.0,0,.08);cover(p,'capF');cover(p,'capB')
        for p,e in(('fL','hemL'),('fR','hemR'),('back','hem')):hem(p,e,3.0,0,.08)
        q=rs([(-26*k,-13*k),(26*k,-13*k)]);sh.ridge('back',q,-.08,.16);sh.stitch('back',inset(q,.3,1))
    if kind=='trucker':
        for p,s in(('fL',1),('fR',-1)):
            yk=-19*k;q=rs([(0,yk),(s*28*k,yk-1)]);sh.ridge(p,q,-.09,.16);sh.stitch(p,inset(q,.3,1));sh.stitch(p,inset(q,.9,1))
            for x0,x1 in((7.5,6.0),(17.5,12.5)):q=rs([(s*x0*k,yk-.2),(s*x1*k,yh(p,'hemL' if s>0 else 'hemR'))]);sh.ridge(p,q,-.08,.16);sh.stitch(p,inset(q,.3,1));sh.stitch(p,inset(q,.9,1))
            sh.patch(p,[(s*6.2*k,yk+.6),(s*18.2*k,yk+.6),(s*18.2*k,yk-4.6),(s*12.2*k,yk-6.6),(s*6.2*k,yk-4.6)],.16,.3,1);btns(p,[(s*12.2*k,yk-4.9)],.8,7);e='open'+('L' if s>0 else 'R');cover(p,e,.5);cover(p,e,3.6);sh.h+=.05*np.clip((3.8-sh.dist(p,rs(E[(p,e)],120),5)[0])/.12+.5,0,1)
            y1=yh(p,'hemL' if s>0 else 'hemR');btns(p,[(s*2.1,y) for y in np.linspace(-9.5*k,y1+4,5)],.85,7);welt(p,(s*15.5*k,y1+3),(s*18.5*k,y1+15*k),1.1)
        q=rs([(-28*k,-17*k),(28*k,-17*k)]);sh.ridge('back',q,-.09,.16);sh.stitch('back',inset(q,.3,1));sh.stitch('back',inset(q,.9,1))
        for s in(1,-1):q=rs([(s*13*k,-17*k),(s*8*k,yh('back'))]);sh.ridge('back',q,-.08,.16);sh.stitch('back',inset(q,.3,1));sh.stitch('back',inset(q,.9,1))
        for p in('cL','cR','hL','hR','hB'):
            for e in('low','up'):cover(p,e,.45)
        for p in('kL','kR','kB'):cover(p,'up',.45)
        for p in('kL','kR'):cover(p,'b' if p=='kL' else 'a',.45)
        for p in('back','fL','fR'):
            for e in('armL','armR','shL','shR'):has(p,e) and (cover(p,e,.3),cover(p,e,.9))
        btns('hL',[(2.1,yh('hL','low')+2.2)],.85,7);[btns('c'+s,[(6*k,E[('c'+s,'low')][0,1]+2.7)],.8,7) for s in'LR']
    if kind in('blazer','coat'):
        for p,s in(('fL',1),('fR',-1)):
            y=yh(p,'hemL' if s>0 else 'hemR');z=y+(24 if kind=='blazer' else 46)*k
            if kind=='blazer':sh.patch(p,[(s*8.5*k,z),(s*22*k,z+1),(s*22*k,z-4.5),(s*8.5*k,z-5.5)],.13,.2);sh.ridge(p,rs([(s*8*k,z+.3),(s*22.4*k,z+1.3)]),-.09,.16)
            else:welt(p,(s*20*k,z-6),(s*13.5*k,z+11),3.4)
            q=rs([(s*11*k,-22*k),(s*11.6*k,-36*k),(s*11.2*k,z+1.5)]);sh.ridge(p,q,-.06,.2)
            for e in('open'+('L' if s>0 else 'R'),'hem'+('L' if s>0 else 'R')):cover(p,e,.5)
        welt('fL',(9.5*k,-22*k),(19*k,-20.8*k),2.2);y0=E[('fL','openL')][0,1];btns('fL',[(1.0,y0-.6),(1.6,y0-11*k)] if kind=='blazer' else [(3.4,y0-2),(3.4,y0-16*k),(3.4,y0-30*k)],1.05 if kind=='blazer' else 1.35,7)
        for p in('lL','lR'):cover(p,'up',.45);cover(p,'nt',.45)
        for p in('kL','kR','kB'):cover(p,'up',.45)
        for p in('sL','sR'):
            q=E[(p,'hem')];hem(p,'hem',3.6,0,.03);x=q[:,0].min()+2.2 if p=='sL' else q[:,0].min()+2.2;btns(p,[(x,q[0,1]+3.2+i*1.9) for i in range(3)],.72,7)
        q=rs([(0,-3),(0,yh('back'))]);sh.ridge('back',q,-.07,.16)
    if kind in('shirt','camp','blouse'):
        if has('fL'):
            for e,p,s in(('openL','fL',1),('openR','fR',-1)):q=rs(E[(p,e)]);sh.stitch(p,q+[s*1.55,0]);sh.h+=.04*np.clip((1.7-abs(sh.dist(p,q,3)[0]))/.12+.5,0,1)*sh.m(p);sh.ridge(p,q+[s*1.75,0],-.06,.14)
            q=E[('fL','openL')];y0,y1=q[:,1].max(),q[:,1].min();btns('fL',[(0,y) for y in np.arange(y0-(1.2 if kind=='camp' else 5.5),y1+7,-9.0*k)],.56,7,.14)
            w=11*k;sh.patch('fL',[(8*k,-20*k),(8*k+w,-20*k),(8*k+w,-31*k),(8*k+w/2,-33*k),(8*k,-31*k)],.05,.22)
            for p,e in(('fL','hemL'),('fR','hemR'),('back','hem')):hem(p,e,.8,0,.04)
        else:hem('front','hem',1.4,0,.04);hem('back','hem',1.4,0,.04)
        q=rs([(-26*k,-11*k),(26*k,-11*k)]);sh.ridge('back',q,-.07,.15);sh.stitch('back',inset(q,.25,1))
        if kind=='shirt':
            for x in(-1.6,1.6):sh.ridge('back',rs([(x*k,-11*k),(x*k*1.6,-40*k)]),-.09,.3)
        for p in('kL','kR','kB'):cover(p,'up',.5)
        for p,e in(('kL','b'),('kR','a')):cover(p,e,.5)
        for p in('cL','cR'):
            for e in('low','up'):cover(p,e,.45)
            if has(p):btns(p,[(3.5*k,np.mean(E[(p,'low')][:,1])+3)],.5,7,.14)
        for p in('sL','sR'):
            if has('c'+p[1]):
                x=5*k;y=E[(p,'hem')][0,1];sh.ridge(p,rs([(x,y),(x,y+14*k)]),-.09,.2);sh.stitch(p,rs([(x+1.2,y),(x+1.2,y+14.5*k),(x-1,y+15*k),(x-1,y)],90))
                for i,x in enumerate((-7*k,-3*k,9*k)):sh.ridge(p,rs([(x,y),(x*1.05,y+11*k)]),-.10,.35)
    if kind=='polo':
        y0=E[('fL','openL')][0,1];q=[(-1.7,y0),(1.7,y0),(1.7,y0-15*k),(-1.7,y0-15*k)];sh.patch('fL',[(0,y0),(1.7,y0),(1.7,y0-15*k),(0,y0-15*k)],.05,.2);sh.patch('fR',[(0,y0),(-1.7,y0),(-1.7,y0-15*k),(0,y0-15*k)],.05,.2);btns('fL',[(0,y0-2),(0,y0-7.5*k),(0,y0-12.8*k)],.56,7,.14)
    if kind=='kurta':
        y0=E[('front','neck')][:,1].min();sh.patch('front',[(-1.9,y0),(1.9,y0),(1.9,y0-30*k),(0,y0-32*k),(-1.9,y0-30*k)],.05,.25,1);btns('front',[(0,y) for y in np.linspace(y0-2.5,y0-26*k,5)],.55,7,.15);hem('front','hem',2.6,0,.04);hem('back','hem',2.6,0,.04)
        for p in('front','back'):
            for e in('vsideL','vsideR'):hem(p,e,1.4,0,.04)
        for p in('sL','sR'):hem(p,'hem',2.6,0,.04)
        sh.patch('front',[(8*k,-20*k),(19*k,-20*k),(19*k,-32*k),(8*k,-32*k)],.04,.25)
    if kind=='adress':
        hem('sF','hem',1.6,0,.04);hem('sB','hem',1.6,0,.04);[hem(p,'hem',1.4,0,.04) for p in('sL','sR')]
        for s in(1,-1):sh.ridge('front',rs([(s*9*k,-24*k),(s*8*k,yh('front'))]),-.07,.25);sh.ridge('back',rs([(s*8*k,-20*k),(s*7.6*k,yh('back'))]),-.07,.25)
    if kind=='maxi':hem('front','hem',2.4,0,.04);hem('back','hem',2.4,0,.04)
    # --- trousers and skirts
    fr=[p for p in('fL','fR') if has(p)] if not top_ else [];bk=[p for p in('bL','bR') if has(p)]
    if fr:
        for p in fr:
            s=1;W=E[(p,'waist')];xo,xi=W[0,0],W[1,0];cr=E[(p,'rise')][:,1].min();o=rs(E[(p,'out')],200);oy=lambda y:np.interp(y,o[:,1],o[:,0])
            hy=yh(p)
            if kind in('jeans','wide','shorts','mini','cargo','chino','jogger','bshorts'):
                a=np.array([xo-(.60 if kind in('jeans','wide','shorts') else .42)*(xo-xi),-.1]);b=np.array([oy(-9.5*k if kind in('jeans','wide','shorts') else -17*k),-9.5*k if kind in('jeans','wide','shorts') else -17*k])
                q=sim.curve(a,(a[0]+.6,-7.5*k),(b[0]-3,b[1]+.4),b,n=40) if kind in('jeans','wide','shorts') else rs([a,b]);sh.ridge(p,q,-.14,.2);dn=inset(q,.35,1);up=dn if dn[20,0]<q[20,0] else inset(q,.35,-1);sh.stitch(p,up);sh.ridge(p,inset(q,.5,1 if up is dn else -1),.07,.4)
                if kind in('jeans','wide','shorts'):up2=inset(q,.95,1 if up is dn else -1);sh.stitch(p,up2)
            if kind in('jeans','wide','shorts','cargo','chino') and p=='fL':
                j=sim.curve((xi+4.2,0),(xi+4.3,cr*.45),(xi+4.2,cr*.62),(xi+1.4,cr*.72),(xi+.1,cr*.72),n=50);sh.stitch(p,j);sh.stitch(p,inset(j,.6,1));sh.h+=.05*np.clip((xi+4.2-X.u(p,sh))/.12+.5,0,1)*sh.m(p)*X.above(p,sh,cr*.72)
            if kind in('jeans','wide','shorts','cargo','chino') and p=='fL':cover(p,'rise',.3)
            if den:cover(p,'ins',.3);cover(p,'ins',.9)
            hem(p,'hem',{'jeans':1.4,'wide':1.6,'cargo':2.2,'shorts':1.6,'bshorts':2.4,'chino':3.4}.get(kind,2),0,.10 if den else .05) if kind not in('jogger','leggings') else 0
            if kind=='chino':ky=(hy+cr)/2;sh.ridge(p,rs([(xi*.1+.6,-12*k),(0,hy)]),.13,.13)
            if kind in('jeans','wide','cargo','chino'):
                # folds that wearing leaves: from the crotch to the hip, and across the lap
                for i,(y0,y1,h) in enumerate(((cr+1.5,-13*k,.10),(cr+4,-9.5*k,.08),(cr-1.5,-17.5*k,.08),(cr-5,-23*k,.05))):q=sim.curve((xi+.5,y0),(xi*.4+xo*.2,(y0*.6+y1*.4)-.8),(xo-2.2,y1),n=40);sh.ridge(p,q,h*(1.2 if kind!='chino' else .5),.55);sh.ridge(p,q+[0,-1.4],-h*.7,.7)
            if kind=='cargo':
                y=cr-13;w=9.5;sh.patch(p,[(oy(y)-w,y),(oy(y)+1,y),(oy(y-20)+1,y-20),(oy(y)-w,y-20)],.24,.35,1);sh.patch(p,[(oy(y)-w-.4,y+1.4),(oy(y)+1,y+1.4),(oy(y)+1,y-5),(oy(y)-w-.4,y-5)],.18,.35);btns(p,[(oy(y)-w+3,y-3.4)],.7,7)
                q=rs([(-16,(hy+cr)/2+8),(16,(hy+cr)/2+8)]);sh.ridge(p,q,-.07,.15);sh.stitch(p,inset(q,.3,1))
            if kind in('jogger',):X.cords('wF',1.4,None,15,None,at=(E[('wF','low')][-1,0]/1 if 0 else 0,0))
        for p in bk:
            W=E[(p,'waist')];xo,xi=W[0,0],W[1,0];cr=E[(p,'rise')][:,1].min();o=rs(E[(p,'out')],200);oy=lambda y:np.interp(y,o[:,1],o[:,0]);hy=yh(p);up=W[1,1]
            if kind in('jeans','wide','shorts','cargo'):
                a,b=(xi-.6,up-7.2*k),(oy(-3.4),-3.4);q=rs([a,b]);sh.ridge(p,q,-.09,.16);sh.stitch(p,inset(q,.3,1));sh.stitch(p,inset(q,.9,1))
                cx=(xo+xi)/2+.1;w=min(6.9*k,abs(xo-xi)*.36);y=-8.6*k;tl=np.radians(-3);r=lambda x,yy:(cx+x*np.cos(tl)-yy*np.sin(tl),y+x*np.sin(tl)+yy*np.cos(tl));sh.patch(p,[r(-w,0),r(w,0),r(w*.86,-12*k),r(0,-14.6*k),r(-w*.86,-12*k)],.14,.3,1)
            if kind=='chino':welt(p,((xo+xi)/2-6,-9*k),((xo+xi)/2+6.4,-8.6*k),1.1);sh.ridge(p,rs([(0,-20*k),(0,hy)]),.12,.13)
            if kind in('jeans','wide','shorts','cargo','chino') and p=='bL':cover(p,'rise',.3);cover(p,'rise',.9)
            hem(p,'hem',{'jeans':1.4,'wide':1.6,'cargo':2.2,'shorts':1.6,'bshorts':2.4,'chino':3.4}.get(kind,2),0,.10 if den else .05) if kind not in('jogger','leggings') else 0
            if kind in('jeans','wide','cargo','chino'):
                ky=-(garms.KN['male' if M else 'female'])
                for i,(dy,h) in enumerate(((5,.07),(2,.11),(-1,.12),(-4.5,.08),(-8,.05))):q=sim.curve((oy(ky)-1,ky+dy+1.4),(2,ky+dy-1.4),(-4,ky+dy+.6),(-oy(ky)+1,ky+dy-1),n=40);sh.ridge(p,q,h*(1.2 if kind!='chino' else .5),.5);sh.ridge(p,q+[0,-1.3],-h*.6,.6)
                for y0 in(cr+1,cr-2.5):q=sim.curve((xi*.6-4,y0-1),(0,y0-2.4),(xo-1,y0+3),n=40);sh.ridge(p,q,.08,.6)
            if kind=='cargo':y=cr-13;w=9.5;sh.patch(p,[(oy(y)-w,y),(oy(y)+1,y),(oy(y-20)+1,y-20),(oy(y)-w,y-20)],.24,.35,1);sh.patch(p,[(oy(y)-w-.4,y+1.4),(oy(y)+1,y+1.4),(oy(y)+1,y-5),(oy(y)-w-.4,y-5)],.18,.35);btns(p,[(oy(y)-w+3,y-3.4)],.7,7)
    if has('wF'):
        c=E[('wF','b')][0,0]
        if kind in('jeans','wide','shorts','cargo','chino','mini'):
            for p in('wF','wB'):
                for e in('up','low','lL','lR'):cover(p,e,.35)
            X.loops([('wF',c*.18),('wF',c*.82),('wB',c*.12),('wB',c*.5),('wB',c*.88)]);btns('wF',[(c/2+.4,2.0)],.95 if kind!='chino' else .8,7)
        if kind in('jogger','bshorts','leggings'):
            for p in('wF','wB'):
                q=rs([(0,2),(c,2)],200);kind!='leggings' and (sh.pucker(p,q,.06,2.2,.7,seed=3),sh.stitch(p,rs([(0,1.3),(c,1.3)])),sh.stitch(p,rs([(0,2.7),(c,2.7)])))
            if kind!='leggings':X.cords('wF',1.6,None,15*k,None,at=(c/2,1.9))
        if kind=='mini':
            for p in('front','back'):
                hem(p,'hem',1.8,0,.08)
                if p=='front':
                    q=rs([(0,E[(p,'waist')][:,1].min()),(0,E[(p,'hem')][:,1].min())]);sh.ridge(p,q,-.08,.16);sh.stitch(p,q+[.35,0]);sh.stitch(p,q+[-.35,0])
                    for s in(1,-1):
                        w0=E[(p,'waist')];w0=w0[np.argmax(w0[:,0]*s)];a=w0+np.array([-s*8,-.3]);b=w0+np.array([s*1.6,-9.]);q=sim.curve(a,a+[s*.6,-6],b+[-s*3,.4],b,n=40);sh.ridge(p,q,-.14,.2);sh.stitch(p,inset(q,.35,-s));sh.stitch(p,inset(q,.95,-s))
        if kind=='midi':hem('front','hem',1.8,0,.04);hem('back','hem',1.8,0,.04)
class Extra:
    "small solid things on the cloth: zips, buttons, cords, loops, and the edge of the cloth itself"
    def __init__(s,U,F,PI,names,x,N,pa,pb):
        s.U=U;s.F=F;s.PI=PI;s.names=names;s.x=x;s.N=N;s.pa=pa;s.pb=pb;s.v=[];s.n=[];s.uv=[];s.pt=[];s.pr=[];s.t=[];s.T={};fp=PI[F[:,0]]
        for i,p in enumerate(names):
            m=np.where(fp==i)[0]
            if len(m):s.T[p]=(m,cKDTree(U[F[m]].mean(1)))
        s.todo=[]
    def u(s,p,sh):yy,xx=np.mgrid[0:sh.Q,0:sh.Q];return (xx+.5)/sh.px-sh.off[sh.names.index(p)][0]
    def above(s,p,sh,y):yy,xx=np.mgrid[0:sh.Q,0:sh.Q];return ((yy+.5)/sh.px-sh.off[sh.names.index(p)][1]>y)*1.
    def at(s,p,q):
        "a point of the flat piece, in space. a little outside is fine too"
        m,T=s.T[p];_,i=T.query(q,k=min(12,len(m)));best=None
        for j in np.atleast_1d(i):
            f=s.F[m[j]];a,b,c=s.U[f];d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);v=((q[0]-a[0])*(c[1]-a[1])-(q[1]-a[1])*(c[0]-a[0]))/d;w=((b[0]-a[0])*(q[1]-a[1])-(b[1]-a[1])*(q[0]-a[0]))/d;u=1-v-w;k=min(u,v,w)
            if best is None or k>best[0]:best=(k,f,np.array([u,v,w]))
            if k>=-1e-6:break
        k,f,b=best;P=(s.x[f]*b[:,None]).sum(0);bc=np.clip(b,0,1);n=nrm((s.N[f]*bc[:,None]).sum(0)[None])[0];e1=s.x[f[1]]-s.x[f[0]];e2=s.x[f[2]]-s.x[f[0]];u1=s.U[f[1]]-s.U[f[0]];u2=s.U[f[2]]-s.U[f[0]];d=u1[0]*u2[1]-u1[1]*u2[0];tu=nrm(((e1*u2[1]-e2*u1[1])/d)[None])[0];tu=nrm((tu-n*(tu@n))[None])[0];tv=np.cross(n,tu);tv*=np.sign(tv@((e2*u1[0]-e1*u2[0])/d));j=f[np.argmax(b)];return P,n,tu,tv,(s.pa[j],s.pb[j])
    def add(s,v,n,uv,part,pr,t):o=len(s.v);s.v+=list(v);s.n+=list(n);s.uv+=list(uv);s.pt+=[part]*len(v);s.pr+=[pr]*len(v) if isinstance(pr,tuple) else list(pr);s.t+=[(a+o,b+o,c+o) for a,b,c in t]
    def grid(s,V,N,UV,part,pr,m,closed=False):
        "V: rows of points. m points in a row"
        o=[];r=len(V)//m
        for i in range(r-1):
            for j in range(m-(0 if closed else 1)):a,b,c,d=i*m+j,i*m+(j+1)%m,(i+1)*m+j,(i+1)*m+(j+1)%m;o+=[(a,b,d),(a,d,c)]
        # the outside has to be outside
        VV=np.asarray(V,float);NN=np.asarray(N,float);q=np.array(o);fn=np.cross(VV[q[:,1]]-VV[q[:,0]],VV[q[:,2]]-VV[q[:,0]])
        if (fn*(NN[q[:,0]]+NN[q[:,1]]+NN[q[:,2]])).sum()<0:o=[(x,z,y) for x,y,z in o]
        s.add(V,N,UV,part,pr,o)
    def disc(s,p,q,r,lift,part):s.todo.append(('disc',p,q,r,lift,part))
    def _disc(s,p,q,r,lift,part):
        P,n,a,b,pr=s.at(p,q);r/=100;lf=lift/100;V=[];N=[];UV=[];k=14
        for rr,h,nr in((1.0,-.0008,1.),(1.03,lf*.55,.8),(.93,lf,.25),(.60,lf*.92,-.12),(0.02,lf*.88,0)):
            for i in range(k):t=i/k*2*np.pi;d=a*np.cos(t)+b*np.sin(t);V.append(P+d*r*rr+n*h);N.append(nrm((d*nr+n)[None])[0]);UV.append((5+np.cos(t)*rr,5+np.sin(t)*rr))
        s.grid(V,N,UV,part,pr,k,True)
    def zip_open(s,p,line,side):s.todo.append(('zip',p,line,side,0,0))
    def zip_closed(s,p,line,pull=1):s.todo.append(('zip',p,line,0,1,pull))
    def _zip(s,p,line,side,closed,pull):
        L=rs(line,max(3,int(length_(line)/1.2)));V=[];N=[];UV=[];PR=[];l=0;xs=(-1.0,.0,.45,.45) if not closed else (-.75,-.45,0,.45,.75)
        for i,q in enumerate(L):
            if i:l+=np.linalg.norm(L[i]-L[i-1])
            for j,x in enumerate(xs):
                P,n,a,b,pr=s.at(p,q+np.array([-side*x if not closed else x,0]));h=(-.0022,-.0018,-.0002,-.0024)[j] if not closed else (.0008,.0014,.0020,.0014,.0008)[j];V.append(P+n*h);N.append(n if closed or j<3 else -n);UV.append((5+x*(1 if closed else 1),5+l));PR.append(pr)
        s.grid(V,N,UV,6,PR,len(xs))
        if pull or not closed:
            q=L[0] if closed else L[-1];P,n,a,b,pr=s.at(p,q+np.array([0,-.8 if closed else 1.0]));s.box(P+n*.0030,a,b,n,.0048,.0066,.0028,7,pr);s.box(P+n*.0048-b*.017,a,b,n,.0030,.0125,.0009,7,pr)
    def box(s,c,a,b,n,x,y,z,part,pr):
        for ax,(u,v,w),(p,q,r) in((n,(a,b,n),(x,y,z)),(a,(b,n,a),(y,z,x)),(-a,(n,b,-a),(z,y,x)),(b,(n,a,b),(z,x,y)),(-b,(a,n,-b),(x,z,y))):V=[c+u*p*i+v*q*j+w*r for i,j in((-1,-1),(1,-1),(1,1),(-1,1))];s.add(V,[w]*4,[(5,5)]*4,part,pr,[(0,1,2),(0,2,3)])
    def cords(s,p,dx,neck,ln,p2=None,at=None):s.todo.append(('cord',p,dx,neck,ln,p2,at))
    def _cord(s,p,dx,neck,ln,p2,at):
        for sg in(1,-1):
            if at:q=np.array([at[0]+sg*dx,at[1]]);pp=p
            elif p2:pp=p if sg>0 else p2;q=np.array([sg*dx,neck[np.argmin(abs(neck[:,0]-dx)),1]-1.6])
            else:pp=p;y=rs(neck,60);q=np.array([sg*dx,np.interp(dx,np.sort(abs(y[:,0])),y[np.argsort(abs(y[:,0])),1])-1.5])
            s._disc(pp,q,.42,.08,7);P,n,a,b,pr=s.at(pp,q);r=.0021;m=6;V=[];N=[];UV=[];PR=[];st=16;l_=ln*(1 if sg>0 else 1.12)
            # hangs straight down from its eyelet, and rests on the cloth
            for i in range(st):
                t=i/(st-1);y=l_*t;Q=q+np.array([sg*(.5*np.sin(t*2.2)+.25*np.sin(t*5)),-y]) if not at else None
                if at:
                    C=P+n*(.004+.002*np.sin(t*3))+np.array([sg*(.004*np.sin(t*2.4)+.002),-y/100,0]);nn,aa,pq=n,a,pr
                    try:
                        # over the front of the trousers
                        for w_ in('fL' if sg>0 else 'fR',):
                            if w_ in s.T and y>2.4:
                                W=s.wst.get(w_)
                                if W is not None:R_,nn,aa,_,pq=s.at(w_,W+np.array([-.6,-(y-2.4)]));C=R_+nn*.0045
                    except Exception:pass
                else:R_,nn,aa,_,pq=s.at(pp,Q);C=R_+nn*(.0035+.0012*np.sin(t*4+sg))
                k=1.75 if i>=st-3 else 1
                for j in range(m):th=j/m*2*np.pi;d=aa*np.cos(th)+nn*np.sin(th);V.append(C+d*r*k);N.append(d);UV.append((5+j/m*1.2,5+y));PR.append(pq)
            s.grid(V,N,UV,8,PR,m,True)
    def loops(s,l):s.todo.append(('loops',l))
    def _loops(s,l):
        for p,x in l:
            V=[];N=[];UV=[];PR=[];w=.55
            for i,(y,h) in enumerate(((-1.3,.0008),(-1.1,.0045),(0.8,.0062),(3.0,.0062),(4.3,.0050),(4.5,.0010))):
                for j,(dx,q) in enumerate(((-w,0),(-w,1),(w,1),(w,0))):P,n,a,b,pr=s.at(p,np.array([x+dx,np.clip(y,.1,3.9)]));P=P+np.array([0,(y-np.clip(y,.1,3.9))/100,0]);V.append(P+n*(h if q else h-.0022));N.append(nrm((n+a*np.sign(dx)*.7)[None])[0] if q else a*np.sign(dx));UV.append((s.lo[p][0]+x*.3+dx,s.lo[p][1]+np.clip(y,.4,3.6)));PR.append(pr)
            s.grid(V,N,UV,9,PR,4)
    def build(s):
        for q in s.todo:getattr(s,'_'+q[0])(*q[1:])
def length_(p):return np.linalg.norm(np.diff(np.asarray(p,float),axis=0),axis=1).sum()
def rims(x,N,F,U,PI,w,pa,pb,thick,uvo):
    "the cut edge of a cloth has a thickness: it is folded over"
    fw=w[F];e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);ti=np.tile(np.arange(len(F)),3);k=np.sort(w[e],1);key=k[:,0].astype(np.int64)*(w.max()+1)+k[:,1];u,inv,cnt=np.unique(key,return_inverse=True,return_counts=True);inv=inv.ravel();b=np.where(cnt[inv]==1)[0]
    if not len(b):return None
    E=e[b];fn=nrm(np.cross(x[F[ti[b],1]]-x[F[ti[b],0]],x[F[ti[b],2]]-x[F[ti[b],0]]));d=x[E[:,1]]-x[E[:,0]];o=nrm(np.cross(d,fn));vs=np.unique(E);ix={v:i for i,v in enumerate(vs)};O=np.zeros((w.max()+1,3))
    for q in(0,1):np.add.at(O,w[E[:,q]],o)
    O=nrm(O);t=thick[PI[vs]]/100;X=x[vs];n=N[vs];ou=O[w[vs]];V=[];NN=[]
    for a,b_,c,h in((.32,-.12,.75,.66),(.38,-.55,1,0),(.20,-.94,.6,-.8),(-.6,-1.0,0,-1),(-4.,-1.0,0,-1)):V.append(X+ou*np.maximum(t*a,-.010)[:,None]+n*(t*b_)[:,None]);NN.append(nrm(ou*c+n*h))
    m=len(vs);T=[]
    for (i,j) in E:
        a,b_=ix[i],ix[j];r=[(None,i,j)]
        pr=[i,j]
        for q in range(5):c=('r',q*m+a),('r',q*m+b_);T.append((pr[0],c[0],c[1]));T.append((pr[0],c[1],pr[1]));pr=[c[0],c[1]]
    return dict(v=np.vstack(V),n=np.vstack(NN),src=np.tile(vs,5),t=T,m=m)
def relax(x,w,F,U,it=60):
    "the threads slide on the body until they lie as straight as on the cutting table. only along the cloth, its shape stays"
    n=len(x);T=U[F];I=[];J=[];V=[];fw=w[F]
    for k in range(3):
        a,b,c=T[:,k],T[:,(k+1)%3],T[:,(k+2)%3];p,q=b-a,c-a;ct=(p*q).sum(1)/(abs(p[:,0]*q[:,1]-p[:,1]*q[:,0])+1e-9);ct=np.clip(ct,.08,4);i,j=fw[:,(k+1)%3],fw[:,(k+2)%3];I+=[i,j];J+=[j,i];V+=[ct,ct]
    e=np.sort(np.concatenate([fw[:,[0,1]],fw[:,[1,2]],fw[:,[2,0]]]),1);u,c=np.unique(e,axis=0,return_counts=True);be=u[c==1];bd=np.zeros(n,bool);bd[be.ravel()]=True;I=np.concatenate(I);J=np.concatenate(J);V=np.concatenate(V);k=~bd[I];I=np.concatenate([I[k],be[:,0],be[:,1]]);J=np.concatenate([J[k],be[:,1],be[:,0]]);V=np.concatenate([V[k],np.ones(2*len(be))]);A=sparse.coo_matrix((V,(I,J)),shape=(n,n)).tocsr();dg=np.asarray(A.sum(1)).ravel();A=sparse.diags(1/np.maximum(dg,1e-9))@A;x=x.copy()
    for t in range(it):
        if t%6==0:N=vnorm(x,fw)
        d=A@x-x;d-=N*(d*N).sum(1,keepdims=True);d[dg<1e-9]=0;x+=.6*d
    return x
PV={};BD={}
def body(g):
    if g not in BD:B=gar.Body(g);v,M=gar.standing(B);BD[g]=(B,v,M)
    return BD[g]
def occl(V,F,x,N,rays=26,dist=.32,seed=0,off=.0025):
    import bpy
    from mathutils.bvhtree import BVHTree
    T=BVHTree.FromPolygons(V.tolist(),F.tolist());r=np.random.default_rng(seed);u=(np.arange(rays)+.5)/rays;ph=np.arange(rays)*2.39996;ct=np.sqrt(1-u*.97);st=np.sqrt(1-ct*ct);out=np.zeros(len(x));hit=np.zeros(len(x))
    a=nrm(np.cross(N,np.where(abs(N[:,1:2])<.9,[[0,1,0]],[[1,0,0]])));b=np.cross(N,a);rot=r.random(len(x))*6.28;P=x+N*off;rc=T.ray_cast
    for i in range(len(x)):
        s=0.;q=0
        for k in range(rays):
            t=ph[k]+rot[i];d=N[i]*ct[k]+(a[i]*np.cos(t)+b[i]*np.sin(t))*st[k];h=rc(P[i],d,dist)[3]
            if h is None:s+=1
            else:s+=min(1,(h/dist))**1.2*.8;q+=1
        out[i]=s/rays;hit[i]=q/rays
    return out,hit
@njit(cache=True)
def graph(n,e):return n
def enc(a):return np.ascontiguousarray(a).tobytes()
def export(g,kind,Q=768,sheet=False):
    t0=time.time();z=np.load(D+f'{g}_{kind}.npz');P=pickle.load(open(D+f'{g}_{kind}.pkl','rb'));B,V,M=body(g);pieces=P['pieces'];names=[p[0] for p in pieces];lv=int(z['lv']);U=z['U'];PI=z['PI'];F0,F1,F2=z['F0'],z['F1'],z['F2'];w0,w1,w2=z['w0'],z['w1'],z['w2'];x2=relax(z['x'],w2,F2,U);n0,n1=int(z['n0']),int(z['n1']);E={(p[0],e):np.asarray(q,float) for p in pieces for e,q in p[1]}
    # the filling of a padded jacket: rows between seams
    if kind=='puffer':
        N=vnorm(x2,w2[F2]);acc=np.zeros(len(x2));cn=np.zeros(len(x2));rng=np.random.default_rng(3);kk=1 if g=='male' else .88
        for i,p in enumerate(names):
            m=PI==i;y=U[m][:,1];xx=U[m][:,0];H=8.2*kk
            if p[0] in 'hc':continue
            if p in('nL','nR','nB'):ph=y/(4.25)
            else:ph=(y-y.min())/H if p[0]!='s' else (y-U[m][:,1].min())/(H*.95)
            fr_=ph-np.floor(ph);q=np.sqrt(np.clip(1-(2*fr_-1)**2,0,1))**.9;d=np.minimum(fr_,1-fr_)*H;wv=sum(np.sin(xx*f+a+np.floor(ph)*1.7)*s for f,a,s in((1.9,.3,.5),(3.1,1.1,.35),(5.2,2.,.25)));pk=wv*np.exp(-d/1.1)*.0011
            np.add.at(acc,w2[m],q*.0135*(1 if p[0]!='n' else .6)+pk);np.add.at(cn,w2[m],1)
        x2=x2+N*(acc/np.maximum(cn,1))[:,None]
    N2=vnorm(x2,w2[F2]);X1=x2[w2][:n1];nw1=int(w1.max()+1);x1=np.zeros((nw1,3));x1[w1]=X1;N1w=vnorm(x1,w1[F1]);nc=int(w0.max()+1);x0=np.zeros((nc,3));x0[w0]=X1[:n0]
    # parents of the middle points
    e=np.concatenate([F0[:,[0,1]],F0[:,[1,2]],F0[:,[2,0]]]);ue=np.unique(np.sort(e,1),axis=0);assert len(ue)==n1-n0;pa=np.concatenate([w0,w0[ue[:,0]]]);pb=np.concatenate([w0,w0[ue[:,1]]])
    U1=np.vstack([U[:n0],(U[ue[:,0]]+U[ue[:,1]])/2])
    # bones
    W1=weights(B,V,x1,w1,PI[:n1],pieces,kind,w1[F1]);W0=np.zeros((nc,W1.shape[1]));W0[w0]=W1[w1[:n0]];si,sw=top4(W0);dn=np.zeros_like(W0);np.put_along_axis(dn,si,sw/255.,1)
    for i in range(4):pass
    dn=np.zeros_like(W0);[np.add.at(dn,(np.arange(nc),si[:,q]),sw[:,q]/255.) for q in range(4)]
    def wt(a,b):
        d=(dn[a]+dn[b])/2;i=np.argsort(-d,1,kind='stable')[:,:4];q=np.take_along_axis(d,i,1);q/=q.sum(1,keepdims=True);return i,q
    def unpose(X,a,b):
        i,q=wt(a,b);T=np.einsum('ij,ijkl->ikl',q,M[i]);Ti=np.linalg.inv(T);return np.einsum('ikl,il->ik',Ti[:,:3,:3],X)+Ti[:,:3,3],Ti[:,:3,:3]
    R1,Ti=unpose(X1,pa,pb)
    # one sheet of paper
    bx=[];lo=[]
    for i,p in enumerate(names):q=U[PI==i];lo.append(q.min(0));bx.append(q.max(0)-q.min(0))
    pos,S=pack([tuple(b) for b in bx]);off=[np.array(pos[i])-lo[i] for i in range(len(names))];OF=np.array(off);UV1=(U1+OF[PI[:n1]])/S;UV2=(U+OF[PI])/S
    tid=np.full((Q,Q),-1,np.int64);bc=np.zeros((Q,Q,3));raster(UV2*Q,F2,Q,tid,bc);ok=tid>=0;pid=np.where(ok,PI[F2[np.maximum(tid,0),0]],-1)
    sh=Sheet(Q,S,off,pid,names);X=Extra(U1,F1,PI[:n1],names,X1,N1w[w1],pa,pb);X.lo={p:off[i] for i,p in enumerate(names)};X.wst={p:E[(p,'waist')].mean(0) for p in names if (p,'waist') in E}
    details(kind,g,sh,E,P['sew'],X)
    # little wrinkles that every cloth has
    c=CR.get(kind,.03);px=Q/S
    if c:
        a=noise(Q,4.2*px,1,(1,1.7));b=noise(Q,2.2*px,2,(1.6,1));d=noise(Q,8*px,4);sh.h+=c*((1-abs(a))*.55+b*.28+d*.8);worn(sh,kind,names,[q[2] for q in pieces])
    # folds: how much the fine cloth leans away from the coarse one
    T=np.maximum(tid,0);nn=nrm((N2[w2[F2[T]]]*bc[...,None]).sum(2));sub=T//len(F1);t1=T%len(F1);CB=np.array([[[1,0,0],[.5,.5,0],[.5,0,.5]],[[0,1,0],[0,.5,.5],[.5,.5,0]],[[0,0,1],[.5,0,.5],[0,.5,.5]],[[.5,.5,0],[0,.5,.5],[.5,0,.5]]]);b1=(CB[sub]*bc[...,None]).sum(2);f=F1[t1];Ng=nrm((N1w[w1[f]]*b1[...,None]).sum(2));p0,p1,p2=X1[f[...,0]],X1[f[...,1]],X1[f[...,2]];u0,u1,u2=U1[f[...,0]],U1[f[...,1]],U1[f[...,2]];e1,e2=p1-p0,p2-p0;d1,d2=u1-u0,u2-u0;dt=d1[...,0]*d2[...,1]-d1[...,1]*d2[...,0];dt=np.where(abs(dt)<1e-9,1e-9,dt);tu=(e1*d2[...,1:2]-e2*d1[...,1:2])/dt[...,None];tv=(e2*d1[...,0:1]-e1*d2[...,0:1])/dt[...,None]
    # directions in which u and v grow, lying on the surface
    fnn=np.cross(tu,tv);r1=np.cross(tv,Ng);r2=np.cross(Ng,tu);sg=np.sign((fnn*Ng).sum(-1,keepdims=True));TT=r1*sg;BB=r2*sg;im=1/np.sqrt(np.maximum(np.maximum((TT**2).sum(-1),(BB**2).sum(-1)),1e-20))[...,None];TT=TT*im;BB=BB*im
    Mt=np.stack([TT,BB,Ng],-1);Mt=np.where(ok[...,None,None],Mt,np.eye(3));Mt=Mt+np.eye(3)*1e-9;ab=np.linalg.solve(Mt,np.where(ok[...,None],nn,np.array([0,0,1.]))[...,None])[...,0];ab/=np.linalg.norm(ab,axis=-1,keepdims=True)+1e-9
    h=np.where(ok,sh.h,0);hx=np.zeros_like(h);hy=np.zeros_like(h);sm=ndimage.gaussian_filter(h,.45);okx=ok&np.roll(ok,1,1)&np.roll(ok,-1,1)&(pid==np.roll(pid,1,1))&(pid==np.roll(pid,-1,1));oky=ok&np.roll(ok,1,0)&np.roll(ok,-1,0)&(pid==np.roll(pid,1,0))&(pid==np.roll(pid,-1,0));hx[okx]=((np.roll(sm,-1,1)-np.roll(sm,1,1))/2*px)[okx];hy[oky]=((np.roll(sm,-1,0)-np.roll(sm,1,0))/2*px)[oky]
    nx=np.clip(ab[...,0]*1.15-hx,-.92,.92);ny=np.clip(ab[...,1]*1.15-hy,-.92,.92)
    # light that does not reach the folds
    bf=np.concatenate([B.f[:,[0,1,2]],B.f[:,[0,2,3]]]);AV=np.vstack([x2,V]);AF=np.vstack([w2[F2],bf+len(x2)]);ao,_=occl(AV,AF,x2,N2,22);ao=np.clip(ao,0,1);aot=(ao[w2[F2[T]]]*bc).sum(2);cv=ndimage.gaussian_filter(h,1.6)-h;aot=np.clip(aot-np.clip(cv*1.6,0,.25)*1.,0,1)
    st=np.clip(1-sh.st/.9,0,1)
    im=np.zeros((2*Q,2*Q),np.float32);qd=[(0,0,nx*.5+.5,.5),(0,1,ny*.5+.5,.5),(1,0,aot,1.),(1,1,st,0.)]
    # around the pieces the colors go on for a bit, so that no edge shows
    ds,ii=ndimage.distance_transform_edt(~ok,return_indices=True)
    for r,cc,a,bg in qd:a=a[ii[0],ii[1]];a=np.where(ds>6,bg,a);im[r*Q:(r+1)*Q,cc*Q:(cc+1)*Q]=a
    im8=np.clip(im*255+.5,0,255).astype(np.uint8);okk,web=cv2.imencode('.webp',im8,[cv2.IMWRITE_WEBP_QUALITY,78]);web=web.tobytes()
    if sheet:cv2.imwrite(f'/home/claude/work/v9/s/at_{g}_{kind}.png',im8)
    # solid little things and the edges of the cloth
    X.build();ev,en,eu,ep,er,et=[np.asarray(q) if len(q) else np.zeros((0,k)) for q,k in((X.v,3),(X.n,3),(X.uv,2),(X.pt,1),(X.pr,2),(X.t,3))]
    fab=garms.make.__globals__;thick=np.array([thk(kind,p[2]) for p in pieces]);part1=np.array([p[2] for p in pieces])[PI[:n1]]
    r=rims(X1,N1w[w1],F1,U1,PI[:n1],w1,pa,pb,thick,None);o=n1;AVx=[];ANn=[];AU=[];AP=[];AR=[];AT=[]
    if r:
        AVx.append(r['v']);ANn.append(r['n']);AU.append(UV1[r['src']]);AP.append(part1[r['src']]);AR.append(np.stack([pa[r['src']],pb[r['src']]],1));cvt=lambda q:n1+q[1] if isinstance(q,tuple) else q;AT.append(np.array([[cvt(a),cvt(b),cvt(c)] for a,b,c in r['t']]));o+=len(r['v'])
    if len(ev):
        AVx.append(ev);ANn.append(en);AP.append(ep.ravel());AR.append(er.astype(int));AT.append(et.astype(int)+o);u=eu/S;AU.append(u);o+=len(ev)
    EV=np.vstack(AVx);EN=np.vstack(ANn);EU=np.clip(np.vstack(AU),0,1);EP=np.concatenate(AP).astype(int);ER=np.vstack(AR).astype(int);ET=np.vstack(AT);RE,TiE=unpose(EV,ER[:,0],ER[:,1]);ENr=nrm(np.einsum('ikl,il->ik',TiE,EN))
    # how far the cloth may swing away from where it hangs
    ew=np.unique(np.sort(np.concatenate([w0[F0][:,[0,1]],w0[F0][:,[1,2]],w0[F0][:,[2,0]]]),1),axis=0);L=np.linalg.norm(x0[ew[:,0]]-x0[ew[:,1]],axis=1);Gm=sparse.coo_matrix((L,(ew[:,0],ew[:,1])),shape=(nc,nc)).tocsr();sd=B.sdf;cl=np.array([sim.samp(sd[1],sd[0],sim.H,*q)[0] for q in x0]);y=x0[:,1];pw=np.zeros(nc,int);pn=np.zeros(nc,'U4')
    for i,p in enumerate(names):pn[w0[PI[:n0]==i]]=p
    if kind in garms.BOTS:anc=np.array([q[0]=='w' for q in pn])|(y>B.hps-.45-.10)&False
    else:anc=(y>B.hps-.085)&np.array([q[0] not in 'okl' for q in pn])|np.array([q in('cL','cR') for q in pn])
    if not anc.any():anc=y>y.max()-.03
    gd=dijkstra(Gm,directed=False,indices=np.where(anc)[0],min_only=True);gd=np.where(np.isfinite(gd),gd,0);sk=kind in('mini','midi','adress','maxi','coat','kurta','kdress','blouse');free=np.clip(gd/.42,0,1);free=free*free*(3-2*free);ot=np.clip((.004+.030*free+np.clip(cl,0,.05)*.45*free+(.09*np.clip((gd-.25)/.5,0,1) if sk else 0))*(.45 if kind in('leggings','kdress') else 1),0,.127);inn=np.clip(np.minimum(np.clip(cl-.004,0,.06)*.8+(.03*np.clip((gd-.3)/.5,0,1) if sk else 0),ot),0,.127)
    lim=np.stack([np.round(ot*2000),np.round(inn*2000)],1).astype(np.uint8)
    # which skin stays visible
    bm=SKIN[g];vis,ht=occl(np.vstack([x2]),w2[F2],V[bm],vnorm(V,bf)[bm],20,.30,1,.0005);cov=np.where(ht>=.999,0,np.clip(1+254*np.clip(vis,0,1),1,255)).astype(np.uint8)
    # skin that touches the cloth, or even stands a little out of it, away from its edges: hidden
    fw2=w2[F2];eb=np.sort(np.concatenate([fw2[:,[0,1]],fw2[:,[1,2]],fw2[:,[2,0]]]),1);ub,cb=np.unique(eb,axis=0,return_counts=True);bv=np.unique(ub[cb==1]);db,_=cKDTree(x2[bv]).query(x2);dk,ik=cKDTree(x2).query(V[bm]);cov[(dk<.0125)&(db[ik]>.016)]=0
    # lower edge of tops, so that trousers under them can be left out
    hy=[]
    if kind in garms.TOPS+garms.DRESS+['under']:
        m=np.isin(PI[:n1],[i for i,p in enumerate(names) if p in('front','back','fL','fR','hF','hB','hL','hR','sF','sB')]);q=R1[m];an=((np.arctan2(q[:,0],q[:,2])/2/np.pi)%1*16).astype(int);hy=[round(float(q[an==i][:,1].min()),3) if (an==i).any() else 9 for i in range(16)]
    bn=sorted(set(si[sw>0].ravel().tolist()));mp={b:i for i,b in enumerate(bn)};si2=np.vectorize(lambda b:mp.get(b,0))(si);nmb=list(B.ix)
    q0=np.round(R1[:n0]*SC).astype(np.int16);avg=(q0[ue[:,0]].astype(int)+q0[ue[:,1]])/2;rsd=np.round(R1[n0:]*SC-np.floor(avg)).astype(np.int16);fd=F0.astype(int).ravel();fdl=np.diff(np.concatenate([[0],fd]));fz=((fdl<<1)^(fdl>>31)).astype(np.uint16);ed=ET.astype(int).ravel();edl=np.diff(np.concatenate([[0],ed]));ez=((edl<<1)^(edl>>31)).astype(np.uint16)
    pl=lambda a:np.ascontiguousarray(a).view(np.uint8).reshape(len(a),-1) # columns lie together: smaller files
    def col(a):
        a=np.ascontiguousarray(a);b=a.view(np.uint8).reshape(a.shape[0]*(a.shape[1] if a.ndim>1 else 1),a.dtype.itemsize) if a.ndim==1 or a.shape[1]==1 else a;
        return b
    def pk(a,delta=False):
        "column after column, low bytes then high bytes, as differences"
        a=np.asarray(a);a=a.reshape(len(a),-1);o=b''
        for c in range(a.shape[1]):
            v=a[:,c].astype(np.int64)
            if delta:v=np.diff(np.concatenate([[0],v]))
            v=v&0xffff if a.dtype.itemsize>1 else v&0xff
            o+=bytes((v&255).astype(np.uint8)) if a.dtype.itemsize==1 else bytes((v&255).astype(np.uint8))+bytes((v>>8).astype(np.uint8))
        return o
    uvq=np.round(UV1[:n0]*65535).astype(np.uint16);blk=[pk(q0,1),pk(uvq,1),pk(w0.astype(np.uint16)[:,None],1),pk(np.array([p[2] for p in pieces],np.uint8)[PI[:n0]][:,None]),pk(si2.astype(np.uint8)),pk(sw.astype(np.uint8)),pk(fz[:,None]),pk(rsd),pk(lim),pk(cov[:,None]),pk(np.round(RE*SC).astype(np.int16),1),pk(np.round(ENr*127).astype(np.int8)),pk(np.round(EU*65535).astype(np.uint16),1),pk(EP.astype(np.uint8)[:,None]),pk(ER.astype(np.uint16),1),pk(ez[:,None])]
    head=dict(n0=n0,nc=nc,t0=len(F0),n1=n1,ev=len(EV),et=len(ET),S=round(float(S),3),b=[nmb[b] for b in bn],hy=hy,cv=len(cov),k=kind,web=len(web),rim=r['m'] if r else 0);hj=json.dumps(head,separators=(',',':')).encode();raw=len(hj).to_bytes(4,'little')+hj+b''.join(blk);c=zlib.compressobj(9,zlib.DEFLATED,-15);df=c.compress(raw)+c.flush();b64=base64.b64encode(len(df).to_bytes(4,'little')+df+web).decode();os.makedirs(OUT,exist_ok=True);fn=f'{g[0]}_{kind}';open(OUT+fn+'.js','w').write(f'PACK["{fn}"]="{b64}"');print(fn,'points',n1+len(EV),'mesh %dK picture %dK'%(len(df)//1024,len(web)//1024),'%.1fs'%(time.time()-t0),flush=True)
MATK={}
def thk(kind,part):
    B=body('male')[0]
    if kind not in MATK:
        # which cloth every part has
        import re;src=open('/home/claude/work/v9/g9/garms.py').read();i=src.index("if kind=='"+kind+"'");m=re.search(r'\{(\d.*?)\}',src[i:]);d={}
        tx=m.group(0) if m else '{}'
        if kind in('jeans','wide','shorts'):tx="{0:'denim',2:'stiff',3:'rib'}"
        d=eval(tx);MATK[kind]=d
    return THICK.get(MATK[kind].get(part,MATK[kind].get(0,'jersey')),.15)
SKIN={}
def skinset(g):
    "the points of the body that can ever be seen: arms, hands, legs, feet, neck and shoulders"
    B,V,M=body(g);ix=B.ix;W=B.W/B.W.sum(1,keepdims=True);nm=list(ix);arm=W[:,[ix[k] for k in nm if any(q in k for q in('UpperArm','Forearm','Hand','Finger','Clavicle'))]].sum(1);leg=W[:,[ix[k] for k in nm if any(q in k for q in('Calf','Foot','Toe'))]].sum(1);y=B.v[:,1];hd=B.j('Head')[1];nk=B.j('Neck')[1]
    m=(arm>.02)|(leg>.02)|(y<(.80 if g=='male' else .79))|(y>nk-.16);m&=y<hd+.045;return m
if __name__=='__main__':
    for g in('male','female'):
        m=skinset(g);SKIN[g]=np.where(m)[0]
    gs=[sys.argv[1]] if sys.argv[1]!='both' else ['male','female'];ks=garms.ALL if sys.argv[2]=='all' else sys.argv[2].split(',')
    for g in gs:
        for k in ks:
            try:export(g,k,sheet='-s' in sys.argv)
            except Exception as e:
                import traceback;print(g,k,'ERROR',traceback.format_exc()[-900:],flush=True)
