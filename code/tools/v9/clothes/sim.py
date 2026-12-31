# sewing and hanging cloth: flat pattern pieces, sewn together, fall onto the body under gravity
import numpy as np,time
from numba import njit
from scipy.spatial import Delaunay,cKDTree
H=.006
def sdf(v,f,h=H,band=.075,pad=.08,name=None,smooth=0):
    import os
    if name and os.path.exists(name):
        z=np.load(name);return z['o'],z['g']
    q=np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]]);a,b,c=v[q[:,0]],v[q[:,1]],v[q[:,2]];ar=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2;rng=np.random.default_rng(1)
    n=np.cross(b-a,c-a);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12;vnm=np.zeros_like(v)
    for k in range(3):np.add.at(vnm,q[:,k],n*ar[:,None])
    vnm/=np.linalg.norm(vnm,axis=1,keepdims=True)+1e-12
    N=600000;t=rng.choice(len(q),N,p=ar/ar.sum());u=rng.random((N,2));s=u.sum(1)>1;u[s]=1-u[s];w=np.stack([1-u.sum(1),u[:,0],u[:,1]],1);P=(v[q[t]]*w[:,:,None]).sum(1);Nn=(vnm[q[t]]*w[:,:,None]).sum(1);Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)
    lo=v.min(0)-pad;hi=v.max(0)+pad;d=np.ceil((hi-lo)/h).astype(int)+1;g=np.full(d,band,np.float32);T=cKDTree(P)
    X=np.stack(np.meshgrid(*[lo[k]+h*np.arange(d[k]) for k in range(3)],indexing='ij'),-1).reshape(-1,3);D,i=T.query(X,distance_upper_bound=band,workers=2);ok=np.isfinite(D);sg=np.sign(((X[ok]-P[i[ok]])*Nn[i[ok]]).sum(1));o=np.full(len(X),band,np.float32);o[ok]=D[ok]*sg;o=o.reshape(d)
    # what is far away and inside
    from scipy.ndimage import label,gaussian_filter
    l,n_=label(o>=band-1e-6);out=l[0,0,0];o[(l>0)&(l!=out)]=-band
    if smooth:o=gaussian_filter(o,smooth)
    if name:np.savez_compressed(name,o=lo,g=o.astype(np.float32))
    return lo,o.astype(np.float32)
@njit(cache=True,fastmath=True)
def samp(g,o,h,x,y,z):
    fx=(x-o[0])/h;fy=(y-o[1])/h;fz=(z-o[2])/h
    i=int(fx);j=int(fy);k=int(fz)
    if i<0 or j<0 or k<0 or i>=g.shape[0]-1 or j>=g.shape[1]-1 or k>=g.shape[2]-1:return .075,0.,0.,0.
    a=fx-i;b=fy-j;c=fz-k
    c00=g[i,j,k]*(1-a)+g[i+1,j,k]*a;c10=g[i,j+1,k]*(1-a)+g[i+1,j+1,k]*a;c01=g[i,j,k+1]*(1-a)+g[i+1,j,k+1]*a;c11=g[i,j+1,k+1]*(1-a)+g[i+1,j+1,k+1]*a
    d=(c00*(1-b)+c10*b)*(1-c)+(c01*(1-b)+c11*b)*c
    gx=((g[i+1,j,k]-g[i,j,k])*(1-b)+(g[i+1,j+1,k]-g[i,j+1,k])*b)*(1-c)+((g[i+1,j,k+1]-g[i,j,k+1])*(1-b)+(g[i+1,j+1,k+1]-g[i,j+1,k+1])*b)*c
    gy=(c10-c00)*(1-c)+(c11-c01)*c;gz=(c01*(1-b)+c11*b)-(c00*(1-b)+c10*b)
    l=(gx*gx+gy*gy+gz*gz)**.5+1e-9;return d,gx/l,gy/l,gz/l
@njit(cache=True,fastmath=True)
def pairs(x,r,mx):
    # neighbours closer than r, by sorting into boxes
    n=x.shape[0];lo=np.zeros(3);
    for k in range(3):lo[k]=x[:,k].min()-1e-4
    d=np.zeros(3,np.int64)
    for k in range(3):d[k]=int((x[:,k].max()-lo[k])/r)+2
    M=d[0]*d[1]*d[2];cnt=np.zeros(M+1,np.int32);c=np.empty(n,np.int64)
    for i in range(n):
        c[i]=(int((x[i,0]-lo[0])/r)*d[1]+int((x[i,1]-lo[1])/r))*d[2]+int((x[i,2]-lo[2])/r);cnt[c[i]+1]+=1
    for i in range(M):cnt[i+1]+=cnt[i]
    pos=cnt.copy();o=np.empty(n,np.int32)
    for i in range(n):o[pos[c[i]]]=i;pos[c[i]]+=1
    out=np.empty((mx,2),np.int32);m=0;r2=r*r
    for i in range(n):
        a=int((x[i,0]-lo[0])/r);b=int((x[i,1]-lo[1])/r);e=int((x[i,2]-lo[2])/r)
        for p in range(max(0,a-1),min(d[0],a+2)):
            for q in range(max(0,b-1),min(d[1],b+2)):
                for s in range(max(0,e-1),min(d[2],e+2)):
                    k=(p*d[1]+q)*d[2]+s
                    for t in range(cnt[k],cnt[k+1]):
                        j=o[t]
                        if j<=i:continue
                        dx=x[i,0]-x[j,0];dy=x[i,1]-x[j,1];dz=x[i,2]-x[j,2]
                        if dx*dx+dy*dy+dz*dz<r2 and m<mx:out[m,0]=i;out[m,1]=j;m+=1
    return out[:m]
@njit(cache=True,fastmath=True)
def steps(x,v,w,E,L,C,g,o,h,off,fr,P,rP,n,dt,grav,damp,pin,pinw,press,F,pr,Q,K,A,sw,ext):
    # E: pairs that keep a distance L with softness C. P: pairs that keep apart (self contact)
    N=x.shape[0];p=np.empty_like(x);al=C/(dt*dt);aq=A/(dt*dt)
    for s in range(n):
        if pr:
            # air inside a padded jacket pushes outwards
            for t in range(F.shape[0]):
                q=press[t]
                if q==0.:continue
                a,b,c=F[t,0],F[t,1],F[t,2];ux=x[b,0]-x[a,0];uy=x[b,1]-x[a,1];uz=x[b,2]-x[a,2];vx=x[c,0]-x[a,0];vy=x[c,1]-x[a,1];vz=x[c,2]-x[a,2];nx=uy*vz-uz*vy;ny=uz*vx-ux*vz;nz=ux*vy-uy*vx
                for k in(a,b,c):v[k,0]+=nx*q*dt;v[k,1]+=ny*q*dt;v[k,2]+=nz*q*dt
        for i in range(N):
            v[i,1]-=grav*dt*(1. if w[i]>0 else 0.)
            for k in range(3):
                v[i,k]+=ext[i,k]*dt;v[i,k]*=damp;p[i,k]=x[i,k];x[i,k]+=v[i,k]*dt
        for e in range(Q.shape[0]):
            i=Q[e,0];j=Q[e,1];k=Q[e,2];l=Q[e,3];a0=K[e,0];a1=K[e,1];a2=K[e,2];a3=K[e,3]
            a=a0*x[i,0]+a1*x[j,0]+a2*x[k,0]+a3*x[l,0]-K[e,4];b=a0*x[i,1]+a1*x[j,1]+a2*x[k,1]+a3*x[l,1]-K[e,5];c=a0*x[i,2]+a1*x[j,2]+a2*x[k,2]+a3*x[l,2]-K[e,6]
            q=1./(w[i]*a0*a0+w[j]*a1*a1+w[k]*a2*a2+w[l]*a3*a3+aq[e]);a*=q;b*=q;c*=q
            t=w[i]*a0;x[i,0]-=t*a;x[i,1]-=t*b;x[i,2]-=t*c;t=w[j]*a1;x[j,0]-=t*a;x[j,1]-=t*b;x[j,2]-=t*c;t=w[k]*a2;x[k,0]-=t*a;x[k,1]-=t*b;x[k,2]-=t*c;t=w[l]*a3;x[l,0]-=t*a;x[l,1]-=t*b;x[l,2]-=t*c
        for it in range(sw):
            for ee in range(E.shape[0]):
                e=ee if it%2==0 else E.shape[0]-1-ee
                i=E[e,0];j=E[e,1];a=x[i,0]-x[j,0];b=x[i,1]-x[j,1];c=x[i,2]-x[j,2];l=(a*a+b*b+c*c)**.5+1e-9;ws=w[i]+w[j]
                if ws==0.:continue
                q=(l-L[e])/(ws+al[e])/l;x[i,0]-=w[i]*q*a;x[i,1]-=w[i]*q*b;x[i,2]-=w[i]*q*c;x[j,0]+=w[j]*q*a;x[j,1]+=w[j]*q*b;x[j,2]+=w[j]*q*c
        for e in range(P.shape[0]):
            i=P[e,0];j=P[e,1];a=x[i,0]-x[j,0];b=x[i,1]-x[j,1];c=x[i,2]-x[j,2];l2=a*a+b*b+c*c
            if l2>=rP[e]*rP[e]:continue
            l=l2**.5+1e-9;ws=w[i]+w[j]
            if ws==0.:continue
            q=(l-rP[e])/ws/l*.5;x[i,0]-=w[i]*q*a;x[i,1]-=w[i]*q*b;x[i,2]-=w[i]*q*c;x[j,0]+=w[j]*q*a;x[j,1]+=w[j]*q*b;x[j,2]+=w[j]*q*c
        for i in range(N):
            if w[i]==0.:continue
            if pinw[i]>0:
                for k in range(3):x[i,k]+=(pin[i,k]-x[i,k])*pinw[i]
            d,nx,ny,nz=samp(g,o,h,x[i,0],x[i,1],x[i,2]);u=off[i]-d
            if u>0:
                if u>.02:u=.02
                x[i,0]+=nx*u;x[i,1]+=ny*u;x[i,2]+=nz*u
                dx=x[i,0]-p[i,0];dy=x[i,1]-p[i,1];dz=x[i,2]-p[i,2];dn=dx*nx+dy*ny+dz*nz;tx=dx-dn*nx;ty=dy-dn*ny;tz=dz-dn*nz;tl=(tx*tx+ty*ty+tz*tz)**.5+1e-12;k=min(1.,fr[i]*u/tl);x[i,0]-=tx*k;x[i,1]-=ty*k;x[i,2]-=tz*k
            for k in range(3):
                q=(x[i,k]-p[i,k])/dt
                if q>4.:q=4.
                if q<-4.:q=-4.
                v[i,k]=q
    return x
# --- pattern pieces ---
def curve(*p,n=40):
    "a smooth line through control points (Bezier)"
    p=np.array(p,float);t=np.linspace(0,1,n)[:,None];k=len(p)-1;from_=np.zeros((n,2));from math import comb
    for i in range(k+1):from_+=comb(k,i)*t**i*(1-t)**(k-i)*p[i]
    return from_
def line(a,b):return np.array([a,b],float)
def length(p):return np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
def at(p,s):
    d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]);s=np.asarray(s)*d[-1];return np.stack([np.interp(s,d,p[:,k]) for k in range(p.shape[1])],-1)
class Piece:
    def __init__(s,name,edges,place,part=0,**k):s.name=name;s.edges=edges;s.place=place;s.part=part;s.k=k
class Garment:
    """pieces: list of Piece (sizes in cm). sew: [(piece,edge,piece,edge,flip)]"""
    def __init__(s,pieces,sew,h=2.4,**k):
        s.pieces=pieces;s.sew=sew;s.k=k;pi={p.name:i for i,p in enumerate(pieces)};n={}
        for a,ea,b,eb,fl in sew:
            m=max(2,round(max(length(dict(pieces[pi[a]].edges)[ea]),length(dict(pieces[pi[b]].edges)[eb]))/h));n[(a,ea)]=max(n.get((a,ea),0),m);n[(b,eb)]=max(n.get((b,eb),0),m)
        for _ in range(4):
            for a,ea,b,eb,fl in sew:m=max(n[(a,ea)],n[(b,eb)]);n[(a,ea)]=n[(b,eb)]=m
        U=[];F=[];PI=[];BE={};nv=0
        for i,p in enumerate(pieces):
            bp=[];tag=[]
            for en,pts in p.edges:
                m=n.get((p.name,en)) or max(1,round(length(pts)/h));t=np.arange(m)/m;q=at(pts,t)
                for k_,(tt,qq) in enumerate(zip(t,q)):bp.append(qq);tag.append((en,tt))
                n[(p.name,en)]=m
            bp=np.array(bp);nb=len(bp);lo=bp.min(0);hi=bp.max(0);hy=h*.866;gx=[]
            cx=(lo[0]+hi[0])/2;ny=int((hi[1]-lo[1])/hy)+2;nx=int((hi[0]-lo[0])/h)+3
            for r in range(ny):
                y=lo[1]+r*hy
                for c in range(-nx//2-1,nx//2+2):gx.append((cx+(c+(.5 if r%2 else 0))*h,y))
            gx=np.array(gx);ins=inside(gx,bp);gx=gx[ins];d,_=cKDTree(at(np.vstack([bp,bp[:1]]),np.linspace(0,1,nb*6))).query(gx);gx=gx[d>h*.62];P=np.vstack([bp,gx]);T=Delaunay(P).simplices
            for tr in range(9):
                # every piece of the outline has to be there: points inside that are in the way go
                E_=set(map(tuple,np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1).tolist()));ms=[j for j in range(nb) if tuple(sorted((j,(j+1)%nb))) not in E_]
                if not ms or not len(gx):break
                md=np.array([(bp[j]+bp[(j+1)%nb])/2 for j in ms]);d_,_=cKDTree(md).query(gx);gx=gx[d_>h*(.75+.12*tr)];P=np.vstack([bp,gx]);T=Delaunay(P).simplices
            if ms:
                print('outline',p.name,len(ms))
            cen=P[T].mean(1);T=T[inside(cen,bp)]
            a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]];ar=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0]);T=T[abs(ar)>1e-3*h*h];ar=ar[abs(ar)>1e-3*h*h];T[ar<0]=T[ar<0][:,[0,2,1]]
            if p.k.get('flip'):T=T[:,[0,2,1]]
            st=0
            for en,pts in p.edges:
                m=n[(p.name,en)];BE[(p.name,en)]=np.array([nv+(st+j)%nb for j in range(m+1)]);st+=m
            U.append(P);F.append(T+nv);PI.append(np.full(len(P),i));nv+=len(P)
        s.U=np.vstack(U);s.F=np.vstack(F);s.PI=np.concatenate(PI);s.BE=BE;s.BS={k:(k,np.linspace(0,1,len(v))) for k,v in BE.items()};s.build()
    def build(s):
        "who is sewn to whom"
        n=len(s.U);par=np.arange(n)
        def fd(a):
            while par[a]!=a:par[a]=par[par[a]];a=par[a]
            return a
        for a,ea,b,eb,fl in s.sew:
            x=s.BE[(a,ea)];y=s.BE[(b,eb)];y=y[::-1] if fl else y
            if len(x)!=len(y):raise ValueError((a,ea,b,eb,len(x),len(y)))
            for i,j in zip(x,y):
                i,j=fd(i),fd(j)
                if i!=j:par[max(i,j)]=min(i,j)
        r=np.array([fd(i) for i in range(n)]);u,w=np.unique(r,return_inverse=True);s.w=w.ravel();s.n=len(u)
    def start(s):
        X=np.zeros((len(s.U),3))
        for i,p in enumerate(s.pieces):
            m=s.PI==i;X[m]=p.place(s.U[m])
        x=np.zeros((s.n,3));c=np.zeros(s.n);np.add.at(x,s.w,X);np.add.at(c,s.w,1);s.x=x/c[:,None];s.v=np.zeros_like(s.x);return s
    def finer(s):
        "four triangles out of each one"
        s.hist=getattr(s,'hist',[])+[(s.F.copy(),len(s.U),s.w.copy())]
        F=s.F;e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);es=np.sort(e,1);ue,inv=np.unique(es,axis=0,return_inverse=True);inv=inv.ravel();n=len(s.U);mid=n+inv.reshape(3,-1).T
        U=np.vstack([s.U,(s.U[ue[:,0]]+s.U[ue[:,1]])/2]);PI=np.concatenate([s.PI,s.PI[ue[:,0]]]);X=np.vstack([s.x[s.w],(s.x[s.w[ue[:,0]]]+s.x[s.w[ue[:,1]]])/2]);V=np.vstack([s.v[s.w],(s.v[s.w[ue[:,0]]]+s.v[s.w[ue[:,1]]])/2])
        look={(a,b):n+k for k,(a,b) in enumerate(ue.tolist())};BE={}
        for k,b in s.BE.items():
            o=[]
            for i in range(len(b)-1):
                a,c=int(b[i]),int(b[i+1]);m=look.get((min(a,c),max(a,c)))
                if m is None:raise ValueError(('outline',k,i,len(b)))
                o+=[a,m]
                # the new point lies on the drawn line, not on the shortcut
                pts=dict([p for p in s.pieces if p.name==k[0]][0].edges)[k[1]];U[m]=at(pts,(i+.5)/(len(b)-1))
            o.append(int(b[-1]));BE[k]=np.array(o)
        a,b,c=F.T;x,y,z=mid.T;s.F=np.vstack([np.stack(q,1) for q in((a,x,z),(b,y,x),(c,z,y),(x,y,z))]);s.U=U;s.PI=PI;s.BE=BE;s.par=ue;s.build();xx=np.zeros((s.n,3));vv=np.zeros((s.n,3));cc=np.zeros(s.n);np.add.at(xx,s.w,X);np.add.at(vv,s.w,V);np.add.at(cc,s.w,1);s.x=xx/cc[:,None];s.v=vv/cc[:,None];return s
    def cons(s,mat):
        "what holds the cloth together. mat[piece]=(stretch softness m/N, folding stiffness N m, shrink across, shrink along, kg per square meter)"
        F=s.F;W=s.w;e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);op=np.concatenate([F[:,2],F[:,0],F[:,1]]);pc=s.PI[e[:,0]];M=np.array([mat(p) for p in s.pieces],float);d=(s.U[e[:,0]]-s.U[e[:,1]])*M[pc][:,2:4]/100;l=np.linalg.norm(d,axis=1);we=np.sort(W[e],1);k=we[:,0]*s.n+we[:,1];u,first,inv,cnt=np.unique(k,return_index=True,return_inverse=True,return_counts=True);inv=inv.ravel()
        L=np.zeros(len(u));np.add.at(L,inv,l);L/=cnt;C=np.full(len(u),1e9)
        np.minimum.at(C,inv,M[pc][:,0]);ok=u//s.n!=u%s.n;E=np.stack([u//s.n,u%s.n],1)[ok];Ls=L[ok];Cs=C[ok]
        # folding: over every edge, how far its two triangles are from lying flat (or from the fold that is wanted)
        o=np.argsort(inv,kind='stable');st=np.searchsorted(inv[o],np.arange(len(u)));two=np.where(cnt==2)[0];i0=o[st[two]];i1=o[st[two]+1]
        def cot(ii,ref):
            sc=M[pc[ii]][:,2:4]/100;p0=s.U[e[ii,0]]*sc;p1=s.U[e[ii,1]]*sc;r=s.U[op[ii]]*sc;sw=W[e[ii,0]]!=ref;p0,p1=np.where(sw[:,None],p1,p0),np.where(sw[:,None],p0,p1)
            def ct(a,b):return (a*b).sum(1)/(abs(a[:,0]*b[:,1]-a[:,1]*b[:,0])+1e-12)
            ar=abs((p1-p0)[:,0]*(r-p0)[:,1]-(p1-p0)[:,1]*(r-p0)[:,0])/2;return ct(p1-p0,r-p0),ct(p0-p1,r-p1),ar
        v0=np.minimum(W[e[i0,0]],W[e[i0,1]]);v1=np.maximum(W[e[i0,0]],W[e[i0,1]]);c1,c3,A0=cot(i0,v0);c2,c4,A1=cot(i1,v0);a=W[op[i0]];b=W[op[i1]]
        lim=lambda q:np.clip(q,-6,6);c1,c2,c3,c4=map(lim,(c1,c2,c3,c4));K=np.stack([c3+c4,c1+c2,-c1-c3,-c2-c4],1);kb=np.maximum(M[pc[i0]][:,1],M[pc[i1]][:,1]);seam=pc[i0]!=pc[i1];kb=np.where(seam,kb*2.2,kb);al=(A0+A1)/3/np.maximum(kb,1e-12)
        cr=s.k.get('crease') or ();nm=[p.name for p in s.pieces];ck=np.zeros((len(nm),len(nm)),bool)
        for p_,q_ in cr:
            if p_ in nm and q_ in nm:ck[nm.index(p_),nm.index(q_)]=ck[nm.index(q_),nm.index(p_)]=True
        g=(~ck[pc[i0],pc[i1]])&(a!=b)&(v0!=v1)&(A0>1e-9)&(A1>1e-9);s.Q=np.stack([v0,v1,a,b],1)[g].astype(np.int32);s.K=np.concatenate([K,np.zeros((len(K),3))],1)[g];s.A=al[g];s.nE=len(E)
        if s.k.get('fold') is not None:s.k['fold'](s)
        # weight of every point
        T=s.U[F]*M[s.PI[F[:,0]]][:,None,2:4]/100;ar=abs((T[:,1,0]-T[:,0,0])*(T[:,2,1]-T[:,0,1])-(T[:,1,1]-T[:,0,1])*(T[:,2,0]-T[:,0,0]))/2*M[s.PI[F[:,0]],4];mm=np.zeros(s.n)
        for q in range(3):np.add.at(mm,W[F[:,q]],ar/3)
        s.m=np.maximum(mm,np.median(mm)*.25);return E.astype(np.int32),Ls,Cs
def inside(p,poly):
    x,y=p[:,0],p[:,1];r=np.zeros(len(p),bool);a=poly;b=np.roll(poly,-1,0)
    for (x0,y0),(x1,y1) in zip(a,b):
        if y0==y1:continue
        c=((y0>y)!=(y1>y))&(x<(x1-x0)*(y-y0)/(y1-y0)+x0);r^=c
    return r
def hang(G,S,mat,levels=2,time_=(3.,1.6,1.0),off=.003,fr=.5,grav=9.81,damp=.996,selfr=.9,press=None,pin=None,exf=None,offs=None,log=False,sub=(600,900,1200),sweeps=(1,2,5)):
    SS=S if hasattr(S,'__len__') and not isinstance(S,tuple) else [S];o,g=SS[0];rng=np.random.default_rng(0)
    for lv in range(levels+1):
        if lv:G.finer()
        E,L,C=G.cons(mat);k=rng.permutation(len(E));E,L,C=E[k],L[k],C[k];n=G.n;w=1/G.m;kq=rng.permutation(len(G.Q));Q=G.Q[kq];K=G.K[kq];A=G.A[kq];x=G.x.copy();v=G.v.copy();dt=1/sub[lv];N=int(time_[lv]*sub[lv]);of=np.full(n,off) if offs is None else offs(G);tk=np.array([p.name[0] in 'kl' for p in G.pieces]);th_=np.zeros(n,bool);th_[G.w[tk[G.PI]]]=True;lo_=np.zeros(n,bool);lo_[G.w[~tk[G.PI]]]=True;of=np.where(th_&~lo_,of+.0075,of);ff=np.full(n,fr);ck__=np.array([p.name in('cL','cR','jL','jR','qL','qR','wF','wB') for p in G.pieces]);ff[G.w[ck__[G.PI]]]=1.
        el=np.median(L);r=el*selfr;T=time.time();P=np.zeros((0,2),np.int32);rP=np.zeros(0);pn=np.zeros((n,3));pw=np.zeros(n)
        if pin is not None:pn,pw=pin(G)
        pr=np.zeros(len(G.F));
        if press is not None:pr=press(G)
        ex=np.zeros((n,3));wF=G.w[G.F].astype(np.int32);nb=set(map(tuple,np.sort(E,1).tolist())) if selfr else None;key=None
        if selfr:key=np.unique(np.sort(E,1)@np.array([n,1]))
        ck_=np.array([p.name[0]=='k' for p in G.pieces]);fk=np.zeros(n,bool);fk[G.w[ck_[G.PI]]]=True;fk&=~lo_
        def fold_(lv,t,ex):
            "a hand that holds the collar down while it is being sewn"
            if fk.any():
                q=(1 if lv==0 else .35 if lv==1 else 0)*(1 if t<.75 else 0);ex[fk,1]=-55*q;ex[fk,0]=np.sign(x[fk,0])*np.minimum(1,abs(x[fk,0])/.06)*14*q;ex[fk,2]=np.sign(x[fk,2]+.03)*np.minimum(1,abs(x[fk,2]+.03)/.05)*14*q
            return ex
        # threads get stronger over the first moments, so that the sewing pulls gently
        chunk=max(10,N//(24 if lv else 40));t=0
        pk=-1;chunk=min(chunk,max(6,int(N*.72/len(SS)))) if lv==1 and len(SS)>1 else chunk
        while t<N:
            if len(SS)>1 and lv>=1:
                kk_=min(len(SS)-1,int(t/N/.72*(len(SS)-1)+.5)) if lv==1 else len(SS)-1
                if kk_!=pk:o,g=SS[kk_];pk=kk_
            q=min(1,(t+1)/(N*.35)) if lv==0 else 1;Cq=C*(1+(1-q)*60)
            if selfr and (lv>0 or t>N*.5):
                P=pairs(x,r*1.35,n*40);kk=np.sort(P,1)@np.array([n,1]);ps=np.searchsorted(key,kk);ps[ps==len(key)]=0;P=P[key[ps]!=kk];rP=np.full(len(P),r*.92);tm=th_[P[:,0]]|th_[P[:,1]];rP[tm]=np.minimum(rP[tm],.0065)
            x=steps(x,v,w,E,L,Cq,g,o,H,of,ff,P,rP,min(chunk,N-t),dt,grav,damp,pn,pw,pr,wF,press is not None,Q,K,A,sweeps[lv],fold_(lv,t/N,ex if exf is None else exf(G,lv,t/N,ex)));t+=chunk
        G.x=x;G.v=v*.5;d=np.linalg.norm(x[E[:,0]]-x[E[:,1]],axis=1)/L
        if log:print('  level',lv,'points',n,'threads',len(E),'stretch %.3f %.3f'%(np.median(d),np.percentile(d,99)),'%.1fs'%(time.time()-T))
    return G
