# puts open recordings (Carnegie Mellon) on our own skeleton: whole-body turns, feet that stay on the ground, hands that rest naturally
import numpy as np,re,base64,zlib,json,struct,sys,os
from bvh import read
APP='/home/claude/work/v8/app/people/'
def q2m(q):
    x,y,z,w=[q[...,i] for i in range(4)];return np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1).reshape(q.shape[:-1]+(3,3))
def m2q(m):
    t=np.trace(m,axis1=-2,axis2=-1);K=np.zeros(m.shape[:-2]+(4,4));a=m
    K[...,0,0]=a[...,0,0]-a[...,1,1]-a[...,2,2];K[...,1,1]=a[...,1,1]-a[...,0,0]-a[...,2,2];K[...,2,2]=a[...,2,2]-a[...,0,0]-a[...,1,1];K[...,3,3]=t
    K[...,1,0]=K[...,0,1]=a[...,0,1]+a[...,1,0];K[...,2,0]=K[...,0,2]=a[...,0,2]+a[...,2,0];K[...,2,1]=K[...,1,2]=a[...,1,2]+a[...,2,1];K[...,3,0]=K[...,0,3]=a[...,2,1]-a[...,1,2];K[...,3,1]=K[...,1,3]=a[...,0,2]-a[...,2,0];K[...,3,2]=K[...,2,3]=a[...,1,0]-a[...,0,1]
    w,v=np.linalg.eigh(K/3);return v[...,:,-1]
def slerp(a,b,t):
    d=(a*b).sum(-1,keepdims=True);b=np.where(d<0,-b,b);d=np.abs(d).clip(0,1);th=np.arccos(d);s=np.sin(th);t=np.asarray(t)
    while t.ndim<a.ndim:t=t[...,None]
    r=np.where(s<1e-4,a*(1-t)+b*t,(np.sin((1-t)*th)*a+np.sin(t*th)*b)/np.maximum(s,1e-6));return r/np.linalg.norm(r,axis=-1,keepdims=True)
def frm(a,b):
    a=a/np.linalg.norm(a,axis=-1,keepdims=True);b=b/np.linalg.norm(b,axis=-1,keepdims=True);v=np.cross(a,b);c=(a*b).sum(-1);K=np.zeros(v.shape[:-1]+(3,3));K[...,0,1]=-v[...,2];K[...,0,2]=v[...,1];K[...,1,0]=v[...,2];K[...,1,2]=-v[...,0];K[...,2,0]=-v[...,1];K[...,2,1]=v[...,0]
    return np.eye(3)+K+K@K*(1/np.maximum(1+c,1e-6))[...,None,None]
def rotY(a):c,s=np.cos(a),np.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def axis(v,a):
    v=np.asarray(v,float);v=v/np.linalg.norm(v);x,y,z=v;c,s=np.cos(a),np.sin(a);C=1-c;return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
def unpack(f):
    s=open(APP+f+'.js').read();m=re.search(r"PACK\[.[^\]]+\]\s*=\s*.([A-Za-z0-9+/=]+)",s);u=zlib.decompress(base64.b64decode(m.group(1)),-15);n=struct.unpack('<I',u[:4])[0];return json.loads(u[4:4+n]),u,4+n
# our skeleton at rest, and the quiet hands of the first recording
def body(i='12'):
    h,_,_=unpack(i);n=h['n'];G=[];P=[]
    for b in h['b']:
        R=q2m(np.array(b[4:8]));p=np.array(b[1:4])
        if b[0]>=0:P.append(P[b[0]]+G[b[0]]@p);G.append(G[b[0]]@R)
        else:P.append(p);G.append(R)
    return dict(n=n,par=[b[0] for b in h['b']],off=np.array([b[1:4] for b in h['b']]),G=np.array(G),P=np.array(P),hip=h['hip'],ix={x:k for k,x in enumerate(n)})
def moves(g):
    h,u,o=unpack(g);nb=len(h['n']);C={}
    def dec(f,ch):
        nonlocal o
        N=f*ch;a=np.frombuffer(u,np.uint8,N*2,o);o+=N*2;v=(a[:N].astype(np.uint16)|(a[N:].astype(np.uint16)<<8)).astype(np.int16).reshape(ch,f).astype(np.int64);return np.cumsum(v,1).T.astype(np.int16)
    for k,v in h['c'].items():
        Q=dec(v[1],nb*3).reshape(-1,nb,3)/h['q'];P=dec(v[1],3)/1e4;w=np.sqrt(np.maximum(0,1-(Q**2).sum(-1,keepdims=True)));C[k]=dict(q=np.concatenate([Q,w],-1),p=P,d=v[2])
    return h['n'],h['hip'],C
MAP=[('Pelvis','Hips'),('Spine','LowerBack'),('Spine1','Spine'),('Spine2','Spine1'),('Neck','Neck'),('Head','Head')]+[(s+' '+a,S+b) for s,S in(('L','Left'),('R','Right')) for a,b in(('Clavicle','Shoulder'),('UpperArm','Arm'),('Forearm','ForeArm'),('Hand','Hand'),('Thigh','UpLeg'),('Calf','Leg'),('Foot','Foot'),('Toe0','ToeBase'))]
KID={'UpperArm':'Forearm','Forearm':'Hand','Thigh':'Calf','Calf':'Foot'}
B=body('12');MN,MH,MC=moves('m');HANDS=MC['idle']['q'][:,:].mean(0);HANDS/=np.linalg.norm(HANDS,axis=-1,keepdims=True)
def fk(Q,P,b=None):
    b=b or B;G={};X={}
    for k,x in enumerate(b['n']):
        p=b['par'][k];L=q2m(Q[:,MN.index(x)]) if x in MN else np.broadcast_to(q2m(np.array([0,0,0,1.])),(len(Q),3,3))
        if x not in MN:continue
        if p<0:G[x]=L;X[x]=P.copy()
        else:pn=b['n'][p];G[x]=G[pn]@L;X[x]=X[pn]+np.einsum('tij,j->ti',G[pn],b['off'][k])
    return G,X
def gauss(a,s):
    if s<=0:return a
    k=np.arange(-int(3*s)-1,int(3*s)+2);w=np.exp(-.5*(k/s)**2);w/=w.sum();p=len(k)//2;q=np.concatenate([np.repeat(a[:1],p,0),a,np.repeat(a[-1:],p,0)]);return np.stack([np.convolve(q[:,i],w,'valid') for i in range(a.shape[1])],1)
# one recording: name, from, to in seconds. face=turn it so the person looks at us at the time 'at' (or give the angle)
def ret(name,a=0,b=None,fps=30,at=0,face=True,pair=None,yaw=None,org=None,hand=.35,ground=True,scale=None):
    r=read(name,fps);n=r['n'];T0=slice(0,1);i0=1+int(round(a*fps));i1=len(r['P']) if b is None else min(len(r['P']),1+int(round(b*fps))+1);G=r['G'];X=r['P'];nt=i1-i0
    j=lambda x:n.index(x);t=slice(i0,i1);D={o:G[t,j(s)]@G[0,j(s)].T for o,s in MAP}
    hipS=X[0,j('LeftUpLeg'),1]-X[0,j('LeftFoot'),1];ix=B['ix'];hipT=B['P'][ix['L Thigh'],1]-B['P'][ix['L Foot'],1];sc=scale or hipT/hipS
    # rest directions: our people rest with the arms half down, the recording starts with the arms out
    A={}
    for o,s in MAP:
        k=o.split(' ')[-1];A[o]=np.eye(3)
        if k in KID:
            c=o.split(' ')[0]+' '+KID[k];d0=B['P'][ix[c]]-B['P'][ix[o]];sn={'UpperArm':'ForeArm','Forearm':'Hand','Thigh':'Leg','Calf':'Foot'}[k];S='Left' if o[0]=='L' else 'Right';d1=X[0,j(S+sn)]-X[0,j(s)];A[o]=frm(d0,d1)
    for s in 'LR':A[s+' Hand']=A[s+' Forearm'];A[s+' Foot']=np.eye(3);A[s+' Clavicle']=np.eye(3)
    W={o:D[o]@A[o]@B['G'][ix[o]] for o,_ in MAP}
    # the neck of the recording has two parts, the hands are noisy: keep a part of their own turn
    W['Neck']=q2m(slerp(m2q(D['Neck']@B['G'][ix['Neck']]),m2q(G[t,j('Neck1')]@G[0,j('Neck1')].T@B['G'][ix['Neck']]),.5*np.ones(nt)))
    rel0=B['G'][ix['L Forearm']].T@B['G'][ix['L Hand']]
    for s in 'LR':
        rel=B['G'][ix[s+' Forearm']].T@B['G'][ix[s+' Hand']];still=W[s+' Forearm']@rel;W[s+' Hand']=q2m(slerp(m2q(still),m2q(W[s+' Hand']),hand*np.ones(nt)))
    root=X[t,j('Hips')]*sc;yw=0
    if yaw is not None:yw=yaw
    elif face:
        q=min(nt-1,max(0,int(round((at-a)*fps))));f=D['Pelvis'][q]@np.array([0,0,1.]);yw=-np.arctan2(f[0],f[2])
    R=rotY(yw);o0=org if org is not None else root[0]*np.array([1,0,1]);W={k:R@v for k,v in W.items()};pel=(root-o0)@R.T
    # where the pelvis of our skeleton is, seen from the middle of the two hips
    hs=(X[t,j('LeftUpLeg')]+X[t,j('RightUpLeg')])/2*sc;pel=(hs-o0)@R.T-np.einsum('tij,j->ti',W['Pelvis'],B['off'][ix['Spine']])-np.einsum('tij,j->ti',W['Spine'],(B['off'][ix['L Thigh']]+B['off'][ix['R Thigh']])/2)
    fl=X[0,j('LeftFoot'),1]*sc-B['P'][ix['L Foot'],1];pel[:,1]-=fl
    # legs reach for the feet of the recording
    an={}
    for s,S in(('L','Left'),('R','Right')):
        y=(X[t,j(S+'Foot')]*sc-o0)@R.T;y[:,1]-=fl;an[s]=y
    return solve(W,pel,an,ground,dict(yaw=yw,org=o0,sc=sc))
def solve(W,pel,an,ground=True,inf=None):
    ix=B['ix'];nt=len(pel);Rp=B['G'][ix['Pelvis']]
    if ground:
        lo=min(an['L'][:,1].min()-B['P'][ix['L Foot'],1],an['R'][:,1].min()-B['P'][ix['R Foot'],1]);
        for s in 'LR':an[s]=an[s]-np.array([0,lo,0])
        pel=pel-np.array([0,lo,0])
    L={};Lq={}
    for s in 'LR':
        th=B['off'][ix[s+' Thigh']];hipp=pel+np.einsum('tij,j->ti',W['Pelvis'],B['off'][ix['Spine']])+np.einsum('tij,j->ti',W['Spine'],th);l1=np.linalg.norm(B['off'][ix[s+' Calf']]);l2=np.linalg.norm(B['off'][ix[s+' Foot']]);d=an[s]-hipp;L_=np.linalg.norm(d,axis=1);Lc=np.minimum(L_,(l1+l2)*.9985);u=d/L_[:,None]
        knee0=hipp+np.einsum('tij,j->ti',W[s+' Thigh'],B['off'][ix[s+' Calf']]);e=knee0-hipp;e=e-(e*u).sum(1,keepdims=True)*u;fw=np.einsum('tij,jk,k->ti',W['Pelvis'],Rp.T,np.array([0,0,1.]));fw=fw-(fw*u).sum(1,keepdims=True)*u
        en=np.linalg.norm(e,axis=1,keepdims=True);w=np.clip(en/.05,0,1);e=e/np.maximum(en,1e-6)*w+fw/np.maximum(np.linalg.norm(fw,axis=1,keepdims=True),1e-6)*(1-w);e/=np.linalg.norm(e,axis=1,keepdims=True)
        ca=np.clip((l1*l1+Lc*Lc-l2*l2)/(2*l1*Lc),-1,1);sa=np.sqrt(1-ca*ca);kn=hipp+u*(ca*l1)[:,None]+e*(sa*l1)[:,None];ft=hipp+u*Lc[:,None]
        W[s+' Thigh']=frm(np.einsum('tij,j->ti',W[s+' Thigh'],B['off'][ix[s+' Calf']]),kn-hipp)@W[s+' Thigh'];W[s+' Calf']=frm(np.einsum('tij,j->ti',W[s+' Calf'],B['off'][ix[s+' Foot']]),ft-kn)@W[s+' Calf']
    Q=np.tile(HANDS,(nt,1,1))
    for k,x in enumerate(MN):
        if x in W:p=B['n'][B['par'][ix[x]]] if B['par'][ix[x]]>=0 else None;Q[:,k]=m2q((np.swapaxes(W[p],-1,-2)@W[x]) if p else W[x])
    for t in range(1,nt):
        s=np.sign((Q[t]*Q[t-1]).sum(-1,keepdims=True));s[s==0]=1;Q[t]*=s
    return dict(q=Q,p=pel,**(inf or {}))
# glue: a goes over into b within n pictures. the place and the direction carry on
def yawof(Q0):
    f=q2m(Q0[MN.index('Pelvis')])@B['G'][B['ix']['Pelvis']].T@np.array([0,0,1.]);return np.arctan2(f[0],f[2])
def move(c,yaw=0,pos=(0,0,0)):
    R=rotY(yaw);q=c['q'].copy();k=MN.index('Pelvis');q[:,k]=m2q(R@q2m(q[:,k]));return dict(q=q,p=c['p']@R.T+np.array(pos))
def cut(c,a,b=None):return dict(q=c['q'][a:b],p=c['p'][a:b])
def join(a,b,n=8,turn=True,y=True):
    # b is put where a ends
    ia=len(a['q'])-n;ya=yawof(a['q'][ia]);yb=yawof(b['q'][0]);d=ya-yb if turn else 0;R=rotY(d);off=a['p'][ia]-(b['p'][0]@R.T);off[1]=0;b=move(b,d,off);n=min(n,len(b['q']));w=np.linspace(0,1,n+2)[1:-1];w=w*w*(3-2*w)
    q=slerp(a['q'][ia:ia+n],b['q'][:n],w[:,None]*np.ones((1,q_.shape[1])) if (q_:=b['q']) is not None else 0);p=a['p'][ia:ia+n]*(1-w[:,None])+b['p'][:n]*w[:,None];r=dict(q=np.concatenate([a['q'][:ia],q,b['q'][n:]]),p=np.concatenate([a['p'][:ia],p,b['p'][n:]]))
    for t in range(1,len(r['q'])):
        s=np.sign((r['q'][t]*r['q'][t-1]).sum(-1,keepdims=True));s[s==0]=1;r['q'][t]*=s
    return r
def warp(c,ts):
    # ts: where in the recording (in pictures, may be between two) every new picture comes from
    ts=np.clip(np.asarray(ts,float),0,len(c['q'])-1.001);i=ts.astype(int);f=ts-i;return dict(q=slerp(c['q'][i],c['q'][i+1],f[:,None]*np.ones((1,c['q'].shape[1]))),p=c['p'][i]*(1-f[:,None])+c['p'][i+1]*f[:,None])
IDLE=dict(q=MC['idle']['q'][:1],p=MC['idle']['p'][:1])
def pack(nm,clips,fps=30,out=APP):
    H={'c':{},'q':8191,'n':MN,'hip':MH};A=[];off=0
    for k,c in clips.items():
        Q,P=c['q'],c['p'];w=np.where(Q[...,3:]<0,-1.,1.);A.append((np.round(Q[...,:3]*w*8191).clip(-8191,8191).astype(np.int16),np.round(P*1e4).clip(-32000,32000).astype(np.int16)));H['c'][k]=[off,len(Q),round((len(Q)-1)/c.get('fps',fps),4),0];off+=len(Q)
        for m in('ev','sp'):
            if m in c:H['c'][k].append(c[m])
    raw=[]
    for q,p in A:
        for x in(q.reshape(len(q),-1),p):
            d=np.diff(x.astype(np.int32),axis=0,prepend=0).astype(np.int16).T.astype('<i2').tobytes();b=np.frombuffer(d,np.uint8);raw.append(np.concatenate([b[0::2],b[1::2]]).tobytes())
    h=json.dumps(H,separators=(',',':')).encode();h+=b' '*(-len(h)%4);z=zlib.compressobj(9,zlib.DEFLATED,-15);s=base64.b64encode(z.compress(np.uint32(len(h)).tobytes()+h+b''.join(raw))+z.flush()).decode();open(f'{out}{nm}.js','w').write(f"PACK['{nm}']='{s}'");print('PACKED',nm,{k:round(v[2],2) for k,v in H['c'].items()},round(len(s)/1024),'KB')

# ---- working on a finished clip
PARN={x:(B['n'][B['par'][B['ix'][x]]] if B['par'][B['ix'][x]]>=0 else None) for x in MN}
def rav(axis_,ang):
    # turns around one axis, one angle for every picture
    v=np.asarray(axis_,float);v=v/np.linalg.norm(v);ang=np.asarray(ang,float);K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+np.sin(ang)[:,None,None]*K+(1-np.cos(ang))[:,None,None]*(K@K)
def setw(c,G,x,R):
    # give a bone a new turn in the world
    p=PARN[x];k=MN.index(x);q=m2q(np.swapaxes(G[p],-1,-2)@R if p else R);s=np.sign((q*c['q'][:,k]).sum(-1,keepdims=True));s[s==0]=1;c['q'][:,k]=q*s
def bendw(c,x,axis_,ang):
    G,_=fk(c['q'],c['p']);setw(c,G,x,rav(axis_,ang)@G[x])
def limb(c,s,arm,tg,pole,w=1.,keep=True):
    a,b,e=[s+' '+k for k in(('UpperArm','Forearm','Hand') if arm else('Thigh','Calf','Foot'))];G,X=fk(c['q'],c['p']);nt=len(c['p']);w=np.broadcast_to(np.asarray(w,float),(nt,))[:,None];tg=np.broadcast_to(np.asarray(tg,float),(nt,3));pole=np.broadcast_to(np.asarray(pole,float),(nt,3))
    p0,p1,p2=X[a],X[b],X[e];l1=np.linalg.norm(B['off'][B['ix'][b]]);l2=np.linalg.norm(B['off'][B['ix'][e]]);t=p2*(1-w)+tg*w;d=t-p0;L=np.linalg.norm(d,axis=1,keepdims=True);Lc=np.minimum(L,(l1+l2)*.998);u=d/L
    ca=np.clip((l1*l1+Lc*Lc-l2*l2)/(2*l1*Lc),-1,1);sa=np.sqrt(1-ca*ca);e0=p1-p0;e0=e0-(e0*u).sum(1,keepdims=True)*u;e0/=np.maximum(np.linalg.norm(e0,axis=1,keepdims=True),1e-6);n=pole-(pole*u).sum(1,keepdims=True)*u;n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6)
    v=e0*(1-w)+n*w;v-=(v*u).sum(1,keepdims=True)*u;v/=np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-6);kn=p0+u*ca*l1+v*sa*l1;en=p0+u*Lc;Re=G[e].copy()
    setw(c,G,a,frm(p1-p0,kn-p0)@G[a]);G2,X2=fk(c['q'],c['p']);setw(c,G2,b,frm(X2[e]-X2[b],en-X2[b])@G2[b])
    if keep:G3,_=fk(c['q'],c['p']);setw(c,G3,e,Re)
def aim(c,x,xd,yd,w=1.):
    # a hand (or foot): its length along xd, its palm towards yd
    G,_=fk(c['q'],c['p']);nt=len(c['p']);xd=np.broadcast_to(np.asarray(xd,float),(nt,3));yd=np.broadcast_to(np.asarray(yd,float),(nt,3));X=xd/np.linalg.norm(xd,axis=1,keepdims=True);Y=yd-(yd*X).sum(1,keepdims=True)*X;Y/=np.linalg.norm(Y,axis=1,keepdims=True);R=np.stack([X,Y,np.cross(X,Y)],-1);w=np.broadcast_to(np.asarray(w,float),(nt,));setw(c,G,x,q2m(slerp(m2q(G[x]),m2q(R),w)))
RESTF={x:m2q((B['G'][B['ix'][PARN[x]]].T@B['G'][B['ix'][x]])[None])[0] for x in MN if 'Finger' in x}
def fist(c,s,w=1.,open_=False):
    nt=len(c['p']);w=np.broadcast_to(np.asarray(w,float),(nt,))
    for f in range(5):
        for j,sfx in enumerate(('','1','2')):
            x=f'{s} Finger{f}{sfx}';k=MN.index(x);r=RESTF[x]
            if open_:a=[-.10,.05,.05][j] if f else [0,-.1,-.1][j]
            else:a=[1.25,1.65,1.05][j] if f else [.35,.55,.75][j]
            q=m2q((q2m(r[None])@axis((0,0,1),a)));
            if not open_ and f==0 and j==0:q=m2q(q2m(q)@axis((1,0,0),(-.5 if s=='L' else .5)))
            c['q'][:,k]=slerp(c['q'][:,k],np.repeat(q,nt,0),w)
def mirror(c):
    # left becomes right
    G,X=fk(c['q'],c['p']);M=np.diag([-1.,1,1]);sw=lambda x:('R'+x[1:] if x[:2]=='L ' else 'L'+x[1:] if x[:2]=='R ' else x);r=dict(q=c['q'].copy(),p=c['p']*np.array([-1,1,1]));D={x:G[x]@B['G'][B['ix'][x]].T for x in MN};N={x:M@D[sw(x)]@M@B['G'][B['ix'][x]] for x in MN}
    for k,x in enumerate(MN):p=PARN[x];r['q'][:,k]=m2q(np.swapaxes(N[p],-1,-2)@N[x] if p else N[x])
    for t in range(1,len(r['q'])):
        s=np.sign((r['q'][t]*r['q'][t-1]).sum(-1,keepdims=True));s[s==0]=1;r['q'][t]*=s
    return r
def ease(t,a,b):x=np.clip((np.asarray(t,float)-a)/(b-a),0,1);return x*x*(3-2*x)
def lock(c,s,a,b,fade=3,at=None):
    # this foot stays exactly where it stands from picture a to b
    G,X=fk(c['q'],c['p']);nt=len(c['p']);f=s+' Foot';tg=(np.median(X[f][a:b+1],0) if at is None else np.asarray(at,float));t=np.arange(nt);w=np.clip((t-(a-fade))/max(1,fade),0,1)*np.clip(((b+fade)-t)/max(1,fade),0,1);w=w*w*(3-2*w);kn=X[s+' Calf']-(X[s+' Thigh']+X[f])/2;fw=np.einsum('tij,jk,k->ti',G['Pelvis'],B['G'][B['ix']['Pelvis']].T,np.array([0,0,1.]));bad=np.linalg.norm(kn,axis=1)<.04;kn[bad]=fw[bad];limb(c,s,False,X[f]*(1-w[:,None])+tg*w[:,None],kn,1.)
def info(c,name=''):
    G,X=fk(c['q'],c['p']);print(name,len(c['q']),'pelvis',np.round(c['p'][0],2),np.round(c['p'][-1],2),'max',round(c['p'][:,1].max(),2),'feet',np.round([X['L Foot'][:,1].min(),X['R Foot'][:,1].min()],2))
