# shoes, built around the real foot of the body: sole, upper, panels, tongue, laces, stitches. our own designs
import sys;sys.path.insert(0,'/home/claude/work/v9/g9')
import numpy as np,json,base64,zlib,cv2,os,time
from scipy import ndimage
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from skimage import measure
import gar,sim,exp
from exp import nrm,vnorm,raster,SC,OUT
H=.00135
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
crv=lambda xs,ys:PchipInterpolator(np.array(xs,float),np.array(ys,float),extrapolate=True)
FT={}
def foot(g):
    "the left foot in its own directions: u forward, v up, w to the outside"
    if g in FT:return FT[g]
    B=gar.Body(g);W=B.W/B.W.sum(1,keepdims=True);m=W[:,[B.ix[k] for k in('L Foot','L Toe0','L Calf')]].sum(1)>.5;v=B.v;an=B.j('L Foot');q=v[m&(v[:,1]<.075)];c=np.cov(q[:,[0,2]].T);w,e=np.linalg.eigh(c);d=e[:,-1]*np.sign(e[1,-1]);f=np.array([d[0],0,d[1]]);r=np.array([d[1],0,-d[0]]);o=np.array([an[0],0,an[2]]);k=m[B.f].all(1);R=np.stack([f,[0,1,0],r]);P=(v-o)@R.T;L=(P[m&(v[:,1]<.09)][:,0]);u0,u1=L.min(),L.max();pf=P[m&(v[:,1]<.12)];bu=np.linspace(u0+.006,u1-.006,16);bv=np.array([pf[abs(pf[:,0]-x)<.011][:,1].min() for x in bu]);bv=np.minimum.accumulate(bv[::1]) if 0 else ndimage.gaussian_filter1d(bv,.8);nm=f'/home/claude/work/v9/g9/foot_{g}.npz';toe=(B.j('L Toe0')-o)@R.T;wc=P[m&(v[:,1]<.05)][:,2];print(g,'bottom of the foot',np.round(bv,3),'foot from %.3f to %.3f'%(u0,u1),'side %.3f %.3f'%(wc.min(),wc.max()),'ankle',an[1],'toe',toe)
    lo=np.array([u0-.03,-.004,-.075]);hi=np.array([u1+.060,.30,.085]);n=np.ceil((hi-lo)/H).astype(int);ax=[lo[i]+H*np.arange(n[i]) for i in range(3)]
    if os.path.exists(nm):D=np.load(nm)['D']
    else:
        bf=np.concatenate([B.f[k][:,[0,1,2]],B.f[k][:,[0,2,3]]]);a,b,c_=P[bf[:,0]],P[bf[:,1]],P[bf[:,2]];nn=np.cross(b-a,c_-a);ar=np.linalg.norm(nn,axis=1);vn=np.zeros_like(P)
        for i in range(3):np.add.at(vn,bf[:,i],nn)
        vn=nrm(vn);rng=np.random.default_rng(1);t=rng.choice(len(bf),260000,p=ar/ar.sum());uu=rng.random((260000,2));s=uu.sum(1)>1;uu[s]=1-uu[s];wt=np.stack([1-uu.sum(1),uu[:,0],uu[:,1]],1);S=(P[bf[t]]*wt[:,:,None]).sum(1);Nn=(vn[bf[t]]*wt[:,:,None]).sum(1);T=cKDTree(S);X=np.stack(np.meshgrid(*[x[::2] for x in ax],indexing='ij'),-1);dd,ii=T.query(X.reshape(-1,3),workers=2);sg=-np.sign(((X.reshape(-1,3)-S[ii])*Nn[ii]).sum(1));D=(dd*sg).reshape(X.shape[:3]).astype(np.float32);D=ndimage.zoom(D,[n[i]/D.shape[i] for i in range(3)],order=1);np.savez_compressed(nm,D=D)
    FT[g]=dict(D=D,ax=ax,lo=lo,n=n,R=R,o=o,u0=u0,u1=u1,yA=an[1],toe=toe,B=B,bu=bu,bv=bv);return FT[g]
def at3(A,F,p,order=1):return ndimage.map_coordinates(A,((np.asarray(p)-F['lo'])/H).reshape(-1,3).T,order=order,mode='nearest').reshape(np.shape(p)[:-1])
def redist(d,sm=.9):
    i=d<=0;o=ndimage.distance_transform_edt(~i)-ndimage.distance_transform_edt(i);o=(o-np.sign(o)*.5)*H;return ndimage.gaussian_filter(o.astype(np.float32),sm)
class SL(list):
    "remembers which piece was made last"
    def __init__(s,o):s.o=o
    def append(s,x):s.o.stpart.append(len(s.o.parts)-1);list.append(s,x)
class Shoe:
    def __init__(s,g,heel=.024,ball=.018,spring=.009,toe=.012,tb=(.046,.024,.040),close=.018,fph=.030):
        F=foot(g);s.F=F;s.g=g;s.k=1 if g=='male' else .92;s.U,s.V,s.W=np.meshgrid(*F['ax'],indexing='ij',sparse=True);s.u0,s.u1=F['u0'],F['u1'];s.L=s.u1-s.u0+toe;s.t=lambda u:(u-s.u0)/s.L # 0 heel, 1 tip
        s.spring=lambda u:spring*ss(.62,1.03,s.t(u))**1.6+.002*ss(.10,-.04,s.t(u));hb=crv([-.2,.12,.40,.62,.8,1.0,1.2],[heel,heel,(heel*.62+ball*.38) if heel-ball>.012 else (heel+ball)/2,ball,ball*.95,ball*.85,ball*.8]);s.thick=lambda u:hb(s.t(u));s.top=lambda u:s.spring(u)+s.thick(u);tp=s.top(s.U);yA=F['yA'];s.tp=tp
        # the foot stands on the sole, not on the ground
        fb=np.interp(np.asarray(s.U),F['bu'],F['bv']);s.fb=fb;v0=np.where(s.V<yA,fb+(s.V-tp)*(yA-fb)/(yA-tp),s.V);I=np.stack(np.broadcast_arrays((s.U-F['lo'][0])/H,(v0-F['lo'][1])/H,(s.W-F['lo'][2])/H));d=ndimage.map_coordinates(F['D'],I,order=1,mode='nearest').astype(np.float32)
        # toes disappear in one round shape
        ue=s.u1+toe-tb[0]*s.k;wt=F['toe'][2]*.35;eb=np.sqrt(((s.U-ue)/(tb[0]*s.k))**2+((s.V-tp-tb[1]*.62)/(tb[1]*s.k))**2+((s.W-wt)/(tb[2]*s.k))**2)-1;d=smin(d,redist(eb*tb[1]*s.k),.030);d=redist(d-close)+close;d=redist(d,1.6);d=np.maximum(d,tp-s.V-.0005);s.last=ndimage.gaussian_filter(d,1.2);s.parts=[];s.h=[];s.st=SL(s);s.stpart=[]
        # the shadow of the foot on the floor
        z=np.where((s.V>tp+(.004 if fph>.02 else .0015))&(s.V<tp+fph),s.last,9).min(1);zb=np.where((s.V>tp+.004)&(s.V<tp+.030),s.last,9).min(1);z=np.where(zb<-.009,zb,z);s.fp=ndimage.gaussian_filter(z,2)[:,None,:]
    def add(s,d,mat,small=0):
        if small:
            q=s.__dict__.setdefault('sm',{})
            if mat in q:np.minimum(s.parts[q[mat]][0],d,out=s.parts[q[mat]][0]);return
            q[mat]=len(s.parts)
        s.parts.append((np.array(d,np.float32),mat))
    # mat: 0 main 1 second 2 accent 3 sole 4 laces 5 tread 6 lining 7 metal
    def sole(s,out=.004,rise=.004,mat=3,flare=.0015,lip=None,cut=None,rd=.004,groove=None):
        sp=s.spring(s.U);x=s.fp-out-flare*(1-np.clip((s.V-sp)/np.maximum(s.tp,.004),0,1));y=np.maximum(sp-s.V,s.V-(s.tp+(rise if not callable(rise) else rise(s.U))));d=smax(x,y,rd)
        if groove is not None:d=d+groove
        if cut is not None:d=np.maximum(d,cut)
        s.add(d,mat);return d
    def tread(s,h=.004,out=.0035,pat='wave',am=1.):
        sp=s.spring(s.U);x=s.fp-out;d=smax(x,np.maximum(sp-s.V,s.V-(sp+h)),.0015);g=am*.0012*(np.sin(s.U*900+np.sin(s.W*300)*1.2)>.2)*(s.V<sp+.0022);s.add(d+g,5)
    def upper(s,c,throat=None,t=.0024,mat=0,pad=0,hollow=True,vmin=.030,ua=.004):
        "c(u): how high it goes. throat: (from u, to u, half width at each end) where the laces are"
        cu=c(s.U);s.c=c;tt=t+pad*np.exp(-(np.maximum(cu-s.V,0)/.011)**2);d=smax(s.last-tt,s.V-cu,.0016)
        s.th=None
        if throat:
            a,b,w0,w1=throat;s.tb=b;s.wc=lambda u:np.interp(u,[a,b],[s.top0(a),s.top0(b)]);tw=np.interp(np.asarray(s.U),[a,b],[w0,w1]);wc=s.wc(np.asarray(s.U));th=np.maximum(abs(s.W-wc)-tw,np.maximum(a-.03-s.U,s.U-b));th=smax(abs(s.W-wc)-tw,s.U-b,.012);th=np.maximum(th,-(s.V-s.tp-vmin));th=np.maximum(th,(ua-np.asarray(s.U)));s.th=th.astype(np.float32);d=smax(d,-th,.0016)
        s.solidup=d
        if hollow:d=np.maximum(d,-(s.last+.0002))
        s.t0=t;s.add(d,mat);s.up=d;return d
    def top0(s,u):
        "middle of the instep at u"
        F=s.F;i=int(np.clip((u-F['lo'][0])/H,0,F['n'][0]-1));a=s.last[i];m=(a<0)&(np.broadcast_to(s.V[0],a.shape)<.115);js=np.where(m.any(1))[0];j=js.max()-2;return F['ax'][2][np.where(a[j]<0)[0]].mean()
    def panel(s,reg,mat=1,h=.0014,stitch=.0022,k=.0011,two=0,hollow=True,under=0):
        "a piece of leather on top. reg: below zero inside"
        lim=s.solidup if not under else smax(s.last-s.t0-.02,s.V-s.c(s.U),.002);d=smax(s.last-s.t0-h,np.asarray(reg,np.float32),k);d=np.maximum(d,s.V-s.c(s.U)-.0004)
        if s.th is not None:d=np.maximum(d,-s.th-.0006)
        if hollow:d=np.maximum(d,-(s.last-.0008))
        s.add(d,mat)
        if stitch:s.st.append((np.broadcast_to(np.asarray(reg,np.float32),s.last.shape),stitch,two))
        return d
    def tongue(s,a,b,w0,w1,up=.0,mat=6,t=.0045):
        wc=s.wc(np.asarray(s.U));tw=np.interp(np.asarray(s.U),[a,b],[w0,w1]);reg=smax(smax(abs(s.W-wc)-tw,s.U-b,.01),s.V-up,.012);reg=np.maximum(reg,-(s.V-s.tp-.02));kw=int(np.clip((float(s.wc(a))-s.F['lo'][2])/H,0,s.F['n'][2]-1));fr=np.array([s.F['ax'][0][np.where(s.last[:,j,kw]<0)[0]].max() if (s.last[:,j,kw]<0).any() else -1. for j in range(s.F['n'][1])]);fr=ndimage.gaussian_filter1d(fr,3)[None,:,None];reg=smax(reg,(fr-.017)-s.U,.012);d=smax(smax(s.last-t+.0022,-(s.last+.0025),.001),reg,.002);s.add(d,mat);return d
    def surf(s,u,w,lift):
        "the point on top of the shoe at (u,w)"
        F=s.F;i=np.clip((u-F['lo'][0])/H,0,F['n'][0]-2);j=np.clip((w-F['lo'][2])/H,0,F['n'][2]-2);col=ndimage.map_coordinates(s.last,np.stack([np.full(F['n'][1],i),np.arange(F['n'][1]),np.full(F['n'][1],j)]),order=1);y=F['ax'][1];q=np.where((col<lift)&(y<s.lmax))[0];return y[q.max()] if len(q) else np.nan
    def tube(s,pts,r,mat,fl=.62):
        "a flat lace along a line"
        pts=np.asarray(pts);F=s.F;D=np.full(s.last.shape,9,np.float32);pad=int(r*3/H)+3
        for a,b in zip(pts[:-1],pts[1:]):
            lo=np.maximum(0,((np.minimum(a,b)-F['lo'])/H).astype(int)-pad);hi=np.minimum(F['n'],((np.maximum(a,b)-F['lo'])/H).astype(int)+pad+1)
            if (hi<=lo).any():continue
            X=np.stack(np.meshgrid(*[F['ax'][k][lo[k]:hi[k]] for k in range(3)],indexing='ij'),-1);e=b-a;t=np.clip(((X-a)@e)/(e@e+1e-12),0,1);q=X-a-t[...,None]*e;n=s.gl[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]];qn=(q*n).sum(-1);d=np.sqrt(np.maximum((q**2).sum(-1)-qn**2,0)+(qn/fl)**2)-r;sl=(slice(lo[0],hi[0]),slice(lo[1],hi[1]),slice(lo[2],hi[2]));D[sl]=np.minimum(D[sl],d*.8)
        s.add(D,mat,1)
    def grad(s):
        g=np.gradient(s.last,H);g=np.stack(g,-1).astype(np.float32);s.gl=g/(np.linalg.norm(g,axis=-1,keepdims=True)+1e-6)
    def ridge_(s,b,top):
        "the line down the front of the foot: from the toes up to the shin"
        F=s.F;wm=float(s.wc(b*.6));O=np.array([-.03,.0]);an=np.linspace(np.arctan2(.045,b-O[0]),np.radians(84),260);R=np.linspace(.03,.26,520);X=O[0]+np.cos(an)[:,None]*R;Y=O[1]+np.sin(an)[:,None]*R;v=at3(s.last,F,np.stack([X,Y,np.full(X.shape,wm)],-1))-.0035;v[Y>.295]=9;hit=[(np.where(q<0)[0].max() if (q<0).any() else -1) for q in v];C=np.array([[X[i,h],Y[i,h]] for i,h in enumerate(hit) if 0<h<515]);C=C[(C[:,0]<b+.004)&(C[:,1]<top)];d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]);q=np.linspace(0,d[-1],80);C=np.stack([np.interp(q,d,C[:,i]) for i in(0,1)],1);C=ndimage.gaussian_filter1d(C,2.5,axis=0,mode='nearest');T=nrm(np.gradient(C,axis=0));s.rg=(C,np.stack([T[:,1],-T[:,0]],1),d[-1]);N=s.rg[1];
        if (N*np.array([1,.6])).sum(1).mean()<0:s.rg=(C,-N,d[-1])
    def on(s,t,w,lift):
        "the point on the shoe at t (0 toes, 1 top) of that line, w to the side"
        C,N,_=s.rg;q=np.clip(t,0,1)*79;i=int(min(78,q));f=q-i;c=C[i]*(1-f)+C[i+1]*f;n=nrm((N[i]*(1-f)+N[i+1]*f)[None])[0];h=np.linspace(.024,-.030,110);P=np.stack([c[0]+n[0]*h,c[1]+n[1]*h,np.full(110,w)],1);v=at3(s.last,s.F,P)-lift;k=np.where(v<0)[0]
        if not len(k):return None
        k=max(1,k[0]);a=v[k-1]/(v[k-1]-v[k]+1e-9);return P[k-1]*(1-a)+P[k]*a
    def laces(s,n,a,b,hw0,hw1,mat=4,r=.0021,lift=.0052,bow=True,top=.2,eye=7,straight=0):
        s.grad();s.ridge_(b,top);ts=np.linspace(.05,.93,n);W=lambda t:float(np.interp(s.rg[0][int(np.clip(t,0,1)*79)][0],[a,b],[s.top0(max(a,.02)),s.top0(b)]));hw=lambda t:np.interp(t,[0,1],[hw1,hw0])+.0050
        def path(t0,w0,t1,w1,l,m=9):
            o=[]
            for q in np.linspace(0,1,m):
                t=t0*(1-q)+t1*q;p=s.on(t,W(t)+(w0*(1-q)+w1*q)*hw(t),l+.0006*np.sin(q*np.pi))
                if p is not None:o.append(p)
            return np.array(o)
        for i,t in enumerate(ts):
            for sd in(-1,1):
                c=s.on(t,W(t)+sd*(hw(t)+.0012),s.t0+.0024)
                if eye and c is not None:s.ring(c,s.gl[tuple(((c-s.F['lo'])/H).astype(int))],.0032,.0012,eye)
            if i<n-1:
                if straight:s.tube(path(t,-1,t,1,lift),r,mat)
                else:s.tube(path(t,-1,ts[i+1],1,lift),r,mat);s.tube(path(t,1,ts[i+1],-1,lift+.0016),r,mat)
        s.tube(path(ts[0],-1,ts[0],1,lift),r,mat);s.tube(path(ts[-1],-1,ts[-1],1,lift),r,mat)
        if bow:
            t=ts[-1]
            for sg in(1,-1):
                lp=[]
                for q in np.linspace(0,1,17):p=s.on(t-.17*np.sin(q*np.pi)*(.4+.6*q),W(t)+sg*(.029*np.sin(q*np.pi)**.8),lift+.0020+.0018*np.sin(q*np.pi));lp+=[p] if p is not None else []
                s.tube(np.array(lp),r*.95,mat);en=[]
                for q in np.linspace(0,1,10):p=s.on(t-.30*q,W(t)+sg*(.016*np.sin(q*2.2)+.004),lift+.0014);en+=[p] if p is not None else []
                s.tube(np.array(en),r*.95,mat)
            p=s.on(t,W(t),lift+.002);s.ball(p,.0040,mat)
    def ball(s,c,r,mat):s.add(np.sqrt((s.U-c[0])**2+((s.V-c[1])/.8)**2+(s.W-c[2])**2)-r,mat)
    def ring(s,c,n,R,r,mat):
        F=s.F;D=np.full(s.last.shape,9,np.float32);p=int((R+r)/H)+3;i=((c-F['lo'])/H).astype(int);lo=np.maximum(0,i-p);hi=np.minimum(F['n'],i+p+1);X=np.stack(np.meshgrid(*[F['ax'][k][lo[k]:hi[k]] for k in range(3)],indexing='ij'),-1)-c;h=X@n;q=np.sqrt(np.maximum((X**2).sum(-1)-h*h,0));D[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]]=np.sqrt((q-R)**2+h*h)-r;s.add(D,mat,1)
    def bump(s,f):s.h.append(f)
COR=np.array([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)],float)
def finish(s,name,tri=7000,Q=640,cov=None,openk=0,info=None,sheet=True):
    import fast_simplification,xatlas
    t0=time.time();F=s.F;D=np.minimum.reduce([p[0] for p in s.parts]);D=np.pad(D[1:-1,1:-1,1:-1],1,constant_values=.01);v,f,_,_=measure.marching_cubes(D,0,spacing=(H,H,H));f=f[:,::-1] if 0 else f
    # only what is one piece with the shoe, no crumbs
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    _,lb=connected_components(coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),shape=(len(v),len(v))),directed=False);cn=np.bincount(lb);ok=cn[lb]>400;f=f[ok[f].all(1)];u,i=np.unique(f,return_inverse=True);v=v[u];f=i.reshape(-1,3)
    n0=len(f);v2,f2=fast_simplification.simplify(v.astype(np.float32),f.astype(np.int32),target_count=tri,agg=6);P=v2+F['lo'];g=np.stack(np.gradient(ndimage.gaussian_filter(D,.7),H),-1)
    def gr(p):o=np.stack([at3(g[...,k],F,p) for k in range(3)],-1);return nrm(o)
    N=gr(P);fn=np.cross(P[f2[:,1]]-P[f2[:,0]],P[f2[:,2]]-P[f2[:,0]]);fl=(fn*N[f2].sum(1)).sum(1);
    if (fl<0).mean()>.5:f2=f2[:,::-1]
    vm,fi,uv=xatlas.parametrize(P.astype(np.float32),f2.astype(np.uint32),N.astype(np.float32));fi=fi.astype(int);P=P[vm];N=N[vm]
    # leave a little air at the border
    uv=uv*(1-8/Q)+4/Q;tid=np.full((Q,Q),-1,np.int64);bc=np.zeros((Q,Q,3));raster(uv*Q,fi,Q,tid,bc);ok=tid>=0;T=fi[tid[ok]];b=bc[ok];p=(P[T]*b[...,None]).sum(1);n0_=nrm((N[T]*b[...,None]).sum(1));ps=p.copy()
    for _ in range(3):ps=ps-gr(ps)*np.clip(at3(D,F,ps),-.002,.002)[:,None]
    pv=np.stack([at3(q[0],F,ps) for q in s.parts]);pi=pv.argmin(0);mat=np.array([q[1] for q in s.parts])[pi];n=gr(ps)
    # height drawn on top: stitches, creases, holes
    ht=lambda q,pi:sum(h(q,pi,s) for h in s.h) if s.h else np.zeros(len(q))
    def stitch(q):
        o=np.zeros(len(q))
        for reg,ins,two,part in s.stp:
            r=at3(reg,F,q)
            for k in range(1+two):
                a=np.abs(r+ins+k*.0026);d=(q@np.array([.86,.62,.55]))/.0036;da=(np.abs(d-np.floor(d)-.5)<.33);o+=np.where(pi==part,-.00035*np.exp(-(a/.0007)**2)+.0006*np.exp(-(a/.00038)**2)*da,0)
        return o
    al=lambda q:ht(q,pi)+stitch(q);e=.0004;h0=al(ps);G=np.stack([(al(ps+np.eye(3)[k]*e)-h0)/e for k in range(3)],-1);n=nrm(n-(G-n*(G*n).sum(1,keepdims=True)))
    ao=np.ones(len(ps))
    for h_,w in((.0025,.35),(.006,.35),(.014,.30),(.03,.2)):ao-=w*np.clip((h_-at3(D,F,ps+gr(ps)*h_))/h_,0,1)
    ao=np.clip(ao-np.clip(-h0*220,0,.3),0,1)
    # directions of the sheet on the little triangles, like the app sees them
    a_,b_,c_=P[T[:,0]],P[T[:,1]],P[T[:,2]];ua,ub,uc=uv[T[:,0]],uv[T[:,1]],uv[T[:,2]];e1,e2=b_-a_,c_-a_;d1,d2=ub-ua,uc-ua;dt=d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0];dt=np.where(abs(dt)<1e-12,1e-12,dt);tu=(e1*d2[:,1:2]-e2*d1[:,1:2])/dt[:,None];tv=(e2*d1[:,0:1]-e1*d2[:,0:1])/dt[:,None];fnn=np.cross(tu,tv);sg=np.sign((fnn*n0_).sum(1,keepdims=True));TT=np.cross(tv,n0_)*sg;BB=np.cross(n0_,tu)*sg;im=1/np.sqrt(np.maximum(np.maximum((TT**2).sum(1),(BB**2).sum(1)),1e-20))[:,None];M=np.stack([TT*im,BB*im,n0_],-1)+np.eye(3)*1e-9;ab=np.linalg.solve(M,n[...,None])[...,0];ab/=np.linalg.norm(ab,axis=1,keepdims=True)
    K=COR[mat];tiles=[ab[:,0]*.5+.5,ab[:,1]*.5+.5,ao,K[:,0],K[:,1],K[:,2]];ds,ii=ndimage.distance_transform_edt(~ok,return_indices=True);im_=np.zeros((2*Q,3*Q),np.float32)
    for k,t in enumerate(tiles):
        a=np.full((Q,Q),(.5,.5,1,0,0,0)[k],np.float32);a[ok]=t;a=a[ii[0],ii[1]];a=np.where(ds>7,(.5,.5,1,0,0,0)[k],a)
        if k>2:a=ndimage.gaussian_filter(a,.55)
        im_[(k//3)*Q:(k//3+1)*Q,(k%3)*Q:(k%3+1)*Q]=a
    im8=np.clip(im_*255+.5,0,255).astype(np.uint8);web=cv2.imencode('.webp',im8,[cv2.IMWRITE_WEBP_QUALITY,76])[1].tobytes()
    if sheet:cv2.imwrite(f'/home/claude/work/v9/s/sh_{name}.png',im8)
    # back into the directions of the body, and which bone holds what
    X=P@F['R']+F['o'];Nw=N@F['R'];ut=F['toe'][0]-.028;wt=ss(ut-.016,ut+.020,P[:,0])*(P[:,1]<.09);wc=ss(.085,.135,P[:,1])*(1-wt);wf=1-wt-wc;sw=np.round(np.stack([wf,wt,wc],1)*255).astype(int);sw[:,0]+=255-sw.sum(1);sw=sw.astype(np.uint8)
    def pk(a,delta=False):
        a=np.asarray(a);a=a.reshape(len(a),-1);o=b''
        for c in range(a.shape[1]):
            v_=a[:,c].astype(np.int64)
            if delta:v_=np.diff(np.concatenate([[0],v_]))
            v_=v_&0xffff if a.dtype.itemsize>1 else v_&0xff;o+=bytes((v_&255).astype(np.uint8)) if a.dtype.itemsize==1 else bytes((v_&255).astype(np.uint8))+bytes((v_>>8).astype(np.uint8))
        return o
    fd=fi[:,[0,2,1]].ravel();dl=np.diff(np.concatenate([[0],fd]));fz=((dl<<1)^(dl>>31)).astype(np.uint16);us=np.linspace(s.u0-.01,s.u1+.02,24)
    hd=dict(v=len(X),t=len(fi),web=len(web),open=openk,top=[round(float(x),4) for x in s.top(us)],us=[round(float(us[0]),4),round(float(us[-1]),4)],yA=round(float(F['yA']),4),fb=[round(float(x),4) for x in np.interp(us,F['bu'],F['bv'])],o=[round(float(x),4) for x in F['o']],R=[round(float(x),4) for x in F['R'].ravel()],c=[round(float(x),4) for x in s.c(us)] if hasattr(s,'c') else [],hmax=round(float(X[:,1].max()),3),tb=round(float(s.tb),4) if hasattr(s,'tb') else 9);hd.update(info or {});hj=json.dumps(hd,separators=(',',':')).encode();raw=len(hj).to_bytes(4,'little')+hj+pk(np.round(X*SC).astype(np.int16),1)+pk(np.round(Nw*127).astype(np.int8))+pk(np.round(uv*65535).astype(np.uint16),1)+pk(sw)+pk(fz[:,None]);c=zlib.compressobj(9,zlib.DEFLATED,-15);df=c.compress(raw)+c.flush();open(OUT+name+'.js','w').write(f'PACK["{name}"]="{base64.b64encode(len(df).to_bytes(4,"little")+df+web).decode()}"');print(name,'from',n0,'to',len(fi),'points',len(X),'mesh %dK picture %dK'%(len(df)//1024,len(web)//1024),'%.1fs'%(time.time()-t0),flush=True)
def leather(a=.00012,cre=1):
    "fine grain, and folds where the foot bends"
    def f(q,pi,s):
        t=s.t(q[:,0]);m=np.array([x[1] for x in s.parts])[pi];soft=(m<3)|(m==6);w=np.exp(-((t-.70)/.055)**2)*np.clip((q[:,1]-s.top(q[:,0])-.012)/.02,0,1);z=np.sin((q[:,0]+.12*q[:,2]*np.sin(q[:,2]*60))*1500+np.sin(q[:,2]*140)*1.1);g=np.sin(q[:,0]*5200+np.sin(q[:,2]*3100)*2)*np.sin(q[:,2]*4700+np.sin(q[:,1]*3300)*2);return soft*(g*a*.35-cre*.00030*w*np.maximum(z,0)**2)
    return f
def mesh_(mats=(0,),p=.0026,h=.0005):
    "a knitted upper with little holes"
    def f(q,pi,s):
        m=np.array([x[1] for x in s.parts])[pi];a=np.stack([q[:,0]+q[:,1]*.5,q[:,2]+q[:,1]*.87],1)/p;x=a[:,0]-.5*np.round(a[:,1]/.87);x=x-np.round(x);y=a[:,1]/.87;y=y-np.round(y);r=np.hypot(x,y*.87);return np.isin(m,mats)*(-h*np.exp(-(r/.26)**2))
    return f
def holes(cu,cw,ru,rw,p=.0072,r=.0011,mats=(0,1)):
    "a field of round holes"
    def f(q,pi,s):
        m=np.array([x[1] for x in s.parts])[pi];U=(q[:,0]-cu(s) if callable(cu) else q[:,0]-cu);W=q[:,2]-(cw(s) if callable(cw) else cw);j=np.round(W/(p*.87));x=U-(j%2)*p/2;x=x-np.round(x/p)*p;y=W-j*p*.87;ins=((U/ru)**2+(W/rw)**2<1);return np.isin(m,mats)*ins*(-.0011*np.clip((r-np.hypot(x,y))/.0004+.5,0,1))
    return f
def kind(name,g):
    k=1 if g=='male' else .92;hz=lambda s,pts:crv([s.u0+a*s.L for a,_ in pts],[b*(1 if b<.09 else k) for _,b in pts])
    if name=='high':
        # our own high shoe: a sweep from the heel to the laces, a band around the ankle, a wave on the sole
        s=Shoe(g,heel=.027,ball=.020,spring=.009,toe=.013);c=hz(s,[(-.1,.158),(.02,.162),(.12,.150),(.24,.152),(.34,.170),(.44,.176),(.6,.17),(1.1,.17)]);b=s.u0+.70*s.L;a=.006*k;s.upper(c,throat=(a,b,.021*k,.0135*k),t=.0026,pad=.0042);U,V,W=s.U,s.V,s.W;t=s.t(U);r=lambda f:np.asarray(f,np.float32)
        s.tongue(a,b,.0245*k,.019*k,up=.186*k,mat=0);eye=np.maximum(np.abs(W-s.wc(np.asarray(U)))-np.interp(np.asarray(U),[a,b],[.040*k,.030*k]),np.maximum(t-.745,-(V-.070*k)))
        s.panel(r((t-.985)*0+smax(.735+.10*((np.abs(W-s.wc(np.asarray(U)))/.045)**2)-t,-9+0*V,.01)*s.L),mat=0,h=.0012)
        s.panel(r(smax(V-(s.tp+.024+.016*ss(.80,1.0,t)),(.60-t)*s.L,.004)),mat=1,h=.0022,two=1)
        s.panel(r(smax((t-.21-.10*np.clip((V-.06)/.08,-.4,1))*s.L,V-.118*k,.006)),mat=1,h=.0022,two=1)
        sw=np.abs((V-(.052+.105*np.clip(t-.12,0,1)**1.15*1.0))*1.0)-(.0145*k*np.clip(1.05-t*1.05,0.18,1));s.panel(r(smax(sw,np.maximum((.10-t),(t-.60))*s.L,.004)),mat=2,h=.0032)
        s.panel(r(smax(eye,-(t+.0),.001)),mat=1,h=.0026,two=1);an=np.abs(V-(.1385*k+.010*np.clip(t-.1,0,.4)))-.0105*k;s.panel(r(an),mat=2,h=.0042)
        s.sole(out=.0052,rise=lambda u:.007+.0022*np.sin(s.t(u)*30)*ss(.98,.6,s.t(u))+.006*ss(.86,1.0,s.t(u)),mat=3,flare=.001,rd=.005,groove=.0007*(np.abs(V-s.tp*.52-.0016*np.sin(t*30))<.0011));s.tread(h=.0065,out=.0040);s.laces(8,a,b,.021*k,.0135*k,top=.160*k);s.bump(leather());s.bump(holes(lambda s:s.u0+.86*s.L,lambda s:s.F['toe'][2]*.45,.030*k,.024*k));return s,dict(tri=8200)
    if name=='low':
        s=Shoe(g,heel=.024,ball=.018,spring=.007,toe=.011);c=hz(s,[(-.1,.086),(.0,.088),(.10,.078),(.22,.070),(.34,.078),(.46,.096),(.6,.10),(1.1,.10)]);b=s.u0+.69*s.L;a=.034*k;s.upper(c,throat=(a,b,.019*k,.0125*k),t=.0024,pad=.0040);U,V,W=s.U,s.V,s.W;t=s.t(U);r=lambda f:np.asarray(f,np.float32);wq=np.abs(W-s.wc(np.asarray(U)));s.tongue(a,b,.0225*k,.018*k,up=.124*k,mat=0)
        s.panel(r(smax((t-.17-.09*np.clip((V-.05)/.05,-.5,1))*s.L,V-.2,.004)),mat=1,h=.0018,two=1);s.panel(r(np.maximum(wq-np.interp(np.asarray(U),[a,b],[.037*k,.028*k]),np.maximum((t-.735)*s.L,(.046-V)))),mat=0,h=.0022,two=1);s.panel(r((.745+.085*(wq/.045)**2-t)*s.L),mat=0,h=.0012)
        # one ray of light on the side: narrow at the sole, wide at the laces
        ry=np.abs((t-.36)-(V-s.tp)*2.1)*s.L-(.0012+.115*np.clip(V-s.tp-.004,0,.05));s.panel(r(np.maximum(ry,np.maximum(s.tp+.006-V,wq*-1+.030*k))),mat=2,h=.0013,stitch=0)
        s.sole(out=.0045,rise=.0065,mat=3,flare=.0005,rd=.004,groove=.0006*(np.abs(V-s.tp*.72)<.0009));s.tread(h=.0055,out=.0036);s.laces(6,a,b,.019*k,.0125*k,top=.104*k);s.bump(leather(cre=.8));return s,dict(tri=7000)
    if name=='run':
        s=Shoe(g,heel=.036,ball=.025,spring=.014,toe=.012);c=hz(s,[(-.1,.106),(-.01,.108),(.09,.086),(.22,.074),(.34,.082),(.46,.098),(.6,.10),(1.1,.10)]);b=s.u0+.70*s.L;a=.034*k;s.upper(c,throat=(a,b,.017*k,.0115*k),t=.0024,pad=.0046);U,V,W=s.U,s.V,s.W;t=s.t(U);r=lambda f:np.asarray(f,np.float32);wq=np.abs(W-s.wc(np.asarray(U)));s.tongue(a,b,.0205*k,.017*k,up=.122*k,mat=1)
        s.panel(r(smax((t-.13-.10*np.clip((V-.05)/.05,-.5,1))*s.L,V-.2,.004)),mat=1,h=.0016,stitch=0);s.panel(r(smax(V-(s.tp+.012+.018*ss(.84,1.02,t)+.010*np.sin(t*8+1)*ss(.9,.3,t)),(.12-t)*s.L,.004)),mat=1,h=.0011,stitch=0)
        wv=np.abs(V-(s.tp+.030+.010*np.sin(t*17)*ss(.72,.5,t)+.010*t))-.0030*np.clip(1.25-t*1.1,.2,1);s.panel(r(np.maximum(wv,np.maximum((.10-t)*s.L,(t-.70)*s.L))),mat=2,h=.0012,stitch=0);wv2=np.abs(V-(s.tp+.040+.010*np.sin(t*17)*ss(.72,.5,t)+.010*t))-.0013;s.panel(r(np.maximum(wv2,np.maximum((.10-t)*s.L,(t-.62)*s.L))),mat=2,h=.0011,stitch=0)
        s.panel(r(np.maximum(wq-np.interp(np.asarray(U),[a,b],[.030*k,.023*k]),np.maximum((t-.725)*s.L,(.05-V)))),mat=1,h=.0013,stitch=0)
        s.sole(out=.0065,rise=lambda u:.010+.007*np.sin(s.t(u)*7.4+.4),mat=3,flare=.004,rd=.007,groove=.0016*np.clip(1-np.abs(V-(s.tp*.55+.0045*np.sin(t*7.4+.4)))/.0026,0,1));s.tread(h=.0050,out=.0052);s.laces(6,a,b,.017*k,.0115*k,r=.0018,top=.104*k,eye=0);s.bump(mesh_());return s,dict(tri=7000)
    if name=='boot':
        s=Shoe(g,heel=.036,ball=.018,spring=.009,toe=.013);tp_=.192*k;c=hz(s,[(-.1,tp_),(.1,tp_-.004),(.3,tp_),(.5,tp_+.002),(1.1,tp_)]);b=s.u0+.69*s.L;a=.004;s.upper(c,throat=(a,b,.017*k,.0115*k),t=.0030,pad=.0034);U,V,W=s.U,s.V,s.W;t=s.t(U);r=lambda f:np.asarray(f,np.float32);wq=np.abs(W-s.wc(np.asarray(U)));s.tongue(a,b,.021*k,.017*k,up=tp_+.008,mat=0)
        s.panel(r((.76+.03*np.cos(np.clip(W/.05,-1.5,1.5)*2)-t)*s.L),mat=0,h=.0022,two=1);s.panel(r(smax((t-.20-.06*np.clip((V-.05)/.05,-.5,1))*s.L,V-.112*k,.004)),mat=0,h=.0022,two=1);s.panel(r(np.maximum(wq-np.interp(np.asarray(U),[a,b],[.036*k,.027*k]),np.maximum((t-.74)*s.L,(.052-V)))),mat=0,h=.0024,two=1);s.panel(r(np.maximum((tp_-.022)-V,-9)),mat=1,h=.0022)
        ar=ss(.46,.36,t)*0;s.sole(out=.0062,rise=.0015,mat=5,flare=.0005,rd=.0022,cut=np.minimum((t-.36)*0-9,0)*0+smax(np.minimum(.018*ss(.36,.42,t)*ss(.66,.58,t)+s.spring(U)-V,9),-9+0*V,.002));s.sole(out=.0066,rise=.0036,mat=3,rd=.0018,cut=(s.tp-.0030)-V);s.laces(8,a,b,.017*k,.0115*k,r=.0019,top=tp_-.008);s.bump(leather(a=.0002,cre=1.3));return s,dict(tri=7800)
    if name=='chel':
        s=Shoe(g,heel=.038,ball=.011,spring=.008,toe=.022,tb=(.060,.019,.034));tp_=.158*k;c=hz(s,[(-.1,tp_+.004),(.1,tp_-.006),(.3,tp_+.002),(.5,tp_+.004),(1.1,tp_)]);s.upper(c,t=.0024,pad=.0008);U,V,W=s.U,s.V,s.W;t=s.t(U);r=lambda f:np.asarray(f,np.float32);wc=0
        s.panel(r(np.maximum(np.abs((t-.34)*s.L)-.021*k*np.clip((V-.055)/.09,.15,1.0),(.064*k-V))),mat=1,h=.0009);s.sole(out=.0030,rise=.0008,mat=5,rd=.0016,cut=smax((s.tp-.0042)-V,-(smax((t-.335)*s.L,-9+0*V,.002)),.001)*1);s.sole(out=.0008,rise=-.002,mat=5,rd=.0016,flare=-.0006,cut=(t-.325)*s.L);s.panel(r(np.maximum(np.abs(W+.004)-.0085,np.maximum((t-.10)*s.L,(tp_-.03)-V))),mat=1,h=.0030);s.bump(leather(a=.0001,cre=1.1))
        s.bump(lambda q,pi,s:np.where(np.array([x[1] for x in s.parts])[pi]==1,.0004*np.sin(q[:,0]*4200),0));return s,dict(tri=5200)
    if name=='loaf':
        s=Shoe(g,heel=.026,ball=.010,spring=.007,toe=.018,tb=(.054,.018,.036),fph=.014);c=hz(s,[(-.1,.074),(.0,.076),(.12,.062),(.28,.052),(.42,.056),(.50,.074),(.62,.09),(1.1,.09)]);b=s.u0+.50*s.L;s.upper(c,throat=(.02*k,b,.027*k,.021*k),t=.0031,vmin=.012,ua=.03*k);U,V,W=s.U,s.V,s.W;t=s.t(U);r=lambda f:np.asarray(f,np.float32);w0=np.interp(np.asarray(U),[s.u0+.5*s.L,s.u1],[s.top0(s.u0+.55*s.L),F_w(s)]);wq=np.abs(W-w0);ap=np.maximum(wq-.030*k*np.sqrt(np.clip(1-((t-.60)/.34)**2,0,1)),(.40-t)*s.L);s.panel(r(ap),mat=0,h=.0008,stitch=.0004)
        s.bump(lambda q,pi,s,ap=np.asarray(ap,np.float32):.0016*np.exp(-(at3(ap,s.F,q)/.0014)**2)*(.75+.25*np.sin(q[:,0]*900+q[:,2]*900))*(np.array([x[1] for x in s.parts])[pi]<2));st=np.maximum(np.abs((t-.535)*s.L)-.0115,-(V-s.tp-.010));slot=np.maximum(np.abs((t-.535)*s.L)-.0028,wq-.0125*k);s.panel(r(np.maximum(st,-slot)),mat=1,h=.0030)
        s.sole(out=.0032,rise=.0006,mat=3,rd=.0014,cut=smax((s.tp-.0050)-V,-9+0*V,.001));s.sole(out=.0022,rise=-.003,mat=5,rd=.0014,cut=np.minimum((t-.29)*s.L,(s.spring(U)+.0035)*0+9)*1.);s.tread(h=.003,out=.0026,am=0.);s.bump(leather(a=.00008,cre=.9));return s,dict(tri=5200,openk=1)
    if name=='flat':
        s=Shoe(g,heel=.012,ball=.007,spring=.005,toe=.012,tb=(.048,.015,.034),close=.012,fph=.009);c=hz(s,[(-.1,.052),(.0,.054),(.10,.042),(.3,.030),(.6,.027),(.76,.029),(.84,.05),(1.1,.05)]);b=s.u0+.80*s.L;s.upper(c,throat=(s.u0+.46*s.L,b,.018*k,.0235*k),t=.0033,vmin=.004,ua=s.u0+.46*s.L);U,V,W=s.U,s.V,s.W;t=s.t(U);s.sole(out=.0016,rise=.0004,mat=5,rd=.0012);wm=F_w(s);uu=s.u0+.815*s.L;s.lmax=.1;y=s.surf(uu,wm,.003);[s.add(smax(np.sqrt(((U-uu)/.0065)**2+((V-y)/.0045)**2+((W-wm-sg*.0095)/.0105)**2)*.005-.005,-9+0*V,.001),1) for sg in(1,-1)];s.ball(np.array([uu,y+.001,wm]),.0042,1);s.bump(leather(a=.00007,cre=.4));s.add(np.maximum(s.fp-.0004,np.abs(V-(s.tp-.0014))-.0019),6);return s,dict(tri=4200,openk=2)
    if name=='heel':
        s=Shoe(g,heel=.052,ball=.010,spring=.005,toe=.026,tb=(.062,.015,.031),close=.012,fph=.009);c=hz(s,[(-.1,.094),(.0,.096),(.10,.082),(.3,.060),(.55,.036),(.74,.030),(.82,.05),(1.1,.05)]);b=s.u0+.78*s.L;s.upper(c,throat=(s.u0+.46*s.L,b,.017*k,.0215*k),t=.0033,vmin=.004,ua=s.u0+.46*s.L);U,V,W=s.U,s.V,s.W;t=s.t(U);sp=s.spring(U);s.sole(out=.0014,rise=.0004,mat=5,rd=.0012,cut=(s.tp-.0045)-V);hw=.0185*k+.004*np.clip(V/.05,0,1)**2;hc=s.u0+.0245*k-.004*np.clip(V/.05,0,1);hx=(np.abs((U-hc)/(hw*1.04))**4+np.abs((W-.003)/(hw*1.0))**4)**.25-1;s.add(smax(smax(hx*hw,V-(s.tp+.001),.0015),-V,.0012),1);s.bump(leather(a=.00006,cre=.3));s.add(np.maximum(s.fp-.0004,np.abs(V-(s.tp-.0014))-.0019),6);return s,dict(tri=4600,openk=2)
    if name=='sand':
        s=Shoe(g,heel=.024,ball=.018,spring=.005,toe=.008);c=hz(s,[(-.1,.12),(1.1,.12)]);U,V,W=s.U,s.V,s.W;t=s.t(U);s.c=c;s.t0=.0024;s.th=None;s.solidup=s.last-9;r=lambda f:np.asarray(f,np.float32)
        def strap(reg,mat=0,h=.0028):d=smax(s.last-h,np.asarray(reg,np.float32),.001);d=np.maximum(d,-(s.last-.0002));d=np.maximum(d,(s.tp-.004)-V);s.add(d,mat);s.st.append((np.broadcast_to(np.asarray(reg,np.float32),s.last.shape),.002,0))
        strap(np.abs((t-.70-.35*(W-F_w(s))*1.0)*s.L)-.0125*k);strap(np.abs((t-.60+.35*(W-F_w(s))*1.)*s.L)-.0125*k,h=.0040);strap(np.maximum(np.abs(V-(.062+.030*np.clip(t,0,.5)))-.0095,(t-.44)*s.L));strap(np.maximum(np.abs((t-.40)*s.L-(V-.05)*.5)-.0095,.058-V),h=.0040);s.sole(out=.0040,rise=.0012,mat=3,rd=.003);s.tread(h=.006,out=.0036);bx=np.array([.0,0,.0]);s.bump(leather(a=.00012,cre=0));return s,dict(tri=5200,openk=3)
    if name=='slid':
        s=Shoe(g,heel=.026,ball=.021,spring=.006,toe=.010);c=hz(s,[(-.1,.12),(1.1,.12)]);U,V,W=s.U,s.V,s.W;t=s.t(U);s.c=c;s.t0=.0024;s.th=None;s.solidup=s.last-9;reg=np.asarray(np.abs((t-.625)*s.L)-.036*k,np.float32);d=smax(s.last-.0062,reg,.004);d=np.maximum(d,-(s.last-.0004));d=np.maximum(d,(s.tp-.006)-V);s.add(d,0);s.st.append((np.broadcast_to(reg,s.last.shape),.004,1));p2=np.asarray(np.maximum(np.abs((t-.625)*s.L)-.017*k,np.abs(W-F_w(s))-.026*k),np.float32);d2=smax(s.last-.0074,p2,.002);d2=np.maximum(d2,-(s.last-.003));s.add(d2,1);s.sole(out=.0062,rise=lambda u:.004+.004*ss(.25,.0,s.t(u)),mat=3,rd=.008,flare=.001);s.bump(lambda q,pi,s:np.where(np.array([x[1] for x in s.parts])[pi]==3,.0005*(np.sin(q[:,0]*1100)*np.sin(q[:,2]*1100)>.2)*(q[:,1]>s.top(q[:,0])),0));return s,dict(tri=3800,openk=3)
    raise KeyError(name)
def F_w(s,t=.8):return s.F['toe'][2]*.45*(1 if t>.3 else 0)
KINDS='high low run boot chel loaf flat heel sand slid'.split()
if __name__=='__main__':
    gs=['male','female'] if sys.argv[1]=='both' else [sys.argv[1]];ks=KINDS if sys.argv[2]=='all' else sys.argv[2].split(',')
    for g in gs:
        for k in ks:
            try:
                s,o=kind(k,g);s.stp=[];j=0
                # which layer every stitch belongs to
                for reg,ins,two in s.st:
                    pi=[i for i,p in enumerate(s.parts)];s.stp.append((reg,ins,two,s.stpart[j]));j+=1
                finish(s,g[0]+'_'+k,**o)
            except Exception as e:import traceback;print(g,k,'ERROR',traceback.format_exc()[-900:],flush=True)
