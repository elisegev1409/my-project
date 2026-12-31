# the skin of the free body: arms, hands with nails, legs, feet, neck. shape, bones and a painted relief (knuckles, creases, nails, veins)
import sys;sys.path.insert(0,'/home/claude/work/v9/g9')
import numpy as np,json,base64,zlib,cv2,os
from scipy import ndimage
import exp,gar
from exp import nrm,vnorm,raster,SC,OUT
def quads(g):
    z=np.load(f'/home/claude/work/v9/g9/body_{g}.npz');return z['f'],z['ft'],z['vt']
def info(g):
    B,V,M=exp.body(g);f,ft,vt=quads(g);print(g,'faces',len(f),'uv',vt.shape,vt.min(0),vt.max(0));m=exp.skinset(g);k=m[f].all(1);print('skin points',m.sum(),'faces',k.sum());ix=B.ix;W=B.W/B.W.sum(1,keepdims=True)
    for s in'L':
        h=W[:,[ix[q] for q in ix if q.startswith(s+' ') and('Hand' in q or 'Finger' in q)]].sum(1)>.5;kk=h[f].all(1);u=vt[ft[kk]].reshape(-1,2);print('hand',h.sum(),'uv box',u.min(0),u.max(0));ft_=W[:,[ix[q] for q in ix if q.startswith(s+' ') and('Foot' in q or 'Toe' in q)]].sum(1)>.5;kk=ft_[f].all(1);u=vt[ft[kk]].reshape(-1,2);print('foot',ft_.sum(),u.min(0),u.max(0))
    print([k for k in ix if k.startswith('L ')])
    return B,V,M,f,ft,vt,m
if __name__=='__main__' and 'info' in sys.argv:
    B,V,M,f,ft,vt,m=info('male')
    im=np.full((1000,1000,3),255,np.uint8);k=m[f].all(1);W=B.W/B.W.sum(1,keepdims=True);hd=W[:,[B.ix[q] for q in B.ix if 'Hand' in q or 'Finger' in q]].sum(1)>.5
    for q,t in zip(f[k],ft[k]):
        p=(vt[t]*[1000,-1000]+[0,1000]).astype(np.int32);cv2.polylines(im,[p],True,(200,60,30) if hd[q].all() else (40,40,40),1)
    cv2.imwrite('/home/claude/work/v9/s/uv.png',im)
def cc(P,f,ft,W,uv):
    "one round of smoothing subdivision. the open edge stays where it is"
    n=len(P);e=np.sort(np.concatenate([f[:,[i,(i+1)%4]] for i in range(4)]),1);ue,inv,cnt=np.unique(e,axis=0,return_inverse=True,return_counts=True);inv=inv.ravel().reshape(4,-1).T;m=len(ue)
    def pts(A):
        fp=A[f].mean(1);em=(A[ue[:,0]]+A[ue[:,1]])/2;s=np.zeros((m,A.shape[1]));[np.add.at(s,inv[:,i],fp) for i in range(4)];ep=np.where((cnt==2)[:,None],(em*2+s)/4,em)
        F=np.zeros_like(A);c=np.zeros(n);[np.add.at(F,f[:,i],fp) for i in range(4)];[np.add.at(c,f[:,i],1) for i in range(4)];R=np.zeros_like(A);d=np.zeros(n)
        for i in range(2):np.add.at(R,ue[:,i],em);np.add.at(d,ue[:,i],1)
        b=np.zeros(n,bool);b[ue[cnt==1].ravel()]=True;k=np.maximum(d,1)[:,None];vp=(F/np.maximum(c,1)[:,None]+2*R/k+(k-3)*A)/k;return np.where((b|(c!=d))[:,None],A,vp),ep,fp
    vp,ep,fp=pts(P);w0,w1,w2=W,(W[ue[:,0]]+W[ue[:,1]])/2,W[f].mean(1);P2=np.vstack([vp,ep,fp]);W2=np.vstack([w0,w1,w2]);nf=len(f);F2=[]
    et=np.sort(np.concatenate([ft[:,[i,(i+1)%4]] for i in range(4)]),1);ut,it=np.unique(et,axis=0,return_inverse=True);it=it.ravel().reshape(4,-1).T;U2=np.vstack([uv,(uv[ut[:,0]]+uv[ut[:,1]])/2,uv[ft].mean(1)]);T2=[]
    for i in range(4):F2.append(np.stack([f[:,i],n+inv[:,i],n+m+np.arange(nf),n+inv[:,(i-1)%4]],1));T2.append(np.stack([ft[:,i],len(uv)+it[:,i],len(uv)+len(ut)+np.arange(nf),len(uv)+it[:,(i-1)%4]],1))
    src=np.concatenate([np.arange(n),ue[:,0],f[:,0]]);return P2,np.vstack(F2),np.vstack(T2),W2,U2,src
def build(g,Q=1024):
    B,V,M=exp.body(g);f,ft,vt=quads(g);m=exp.skinset(g);sk=np.where(m)[0];W=B.W/B.W.sum(1,keepdims=True);ix=B.ix;k=m[f].all(1);f=f[k];ft=ft[k]
    gr=lambda s,q:W[:,[ix[x] for x in ix if x.startswith(s+' ') and any(z in x for z in q)]].sum(1)
    hand={s:gr(s,('Hand','Finger'))>.35 for s in'LR'};foot={s:gr(s,('Foot','Toe'))>.5 for s in'LR'};X=B.v[:,0];leg=W[:,[ix[x] for x in ix if any(z in x for z in('Thigh','Calf','Foot','Toe'))]].sum(1)>.5
    P=[];F=[];T=[];Wt=[];UV=[];SRC=[];reg=[];np_=0;nu=0;lay={'hand':(.005,.005,.495,.48),'foot':(.505,.005,.36,.33),'arm':(.005,.50,.53,.46),'leg':(.56,.36,.30,.60),'rest':(.88,.36,.11,.3)}
    parts=[]
    uvc=vt[ft].mean(1)
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    _,lab=connected_components(coo_matrix((np.ones(len(ft)*3),(np.repeat(ft[:,0],3),ft[:,1:].ravel())),shape=(len(vt),len(vt))),directed=False);lf=lab[ft[:,0]];hf_=(hand['L']|hand['R'])[f].all(1);isl=np.zeros(len(f),bool)
    for l in np.unique(lf):
        q=lf==l
        if hf_[q].mean()>.6:isl|=q
    for s in'LR':parts+=[('hand',s,isl&((X[f].mean(1)>0)==(s=='L')))]
    done=parts[0][2]|parts[1][2]
    for s in'LR':q=(uvc[:,1]<.18)&(uvc[:,0]<.37)&((X[f].mean(1)>0)==(s=='L'))&~done;parts.append(('foot',s,q));done|=q
    uvc=vt[ft].mean(1)
    for s in'LR':q=leg[f].all(1)&~done&((X[f].mean(1)>0)==(s=='L'))&(uvc[:,0]<.8);parts.append(('leg',s,q));done|=q
    for s in'LR':q=~done&((X[f].mean(1)>0)==(s=='L'))&(uvc[:,1]>.6)&(uvc[:,0]<.8);parts.append(('arm',s,q));done|=q
    parts.append(('rest','L',~done));bx={}
    for nm,s,q in parts:
        if not q.any():continue
        ff,tt=f[q],ft[q];u,iv=np.unique(ff,return_inverse=True);ff=iv.reshape(ff.shape);ut,it=np.unique(tt,return_inverse=True);tt=it.reshape(tt.shape);p=B.v[u];w=W[u];uv=vt[ut].copy();src=u
        if s=='R':uv[:,0]=-uv[:,0]
        lo,hi=uv.min(0),uv.max(0)
        if nm in bx and s=='R':sc,L0,sz=bx[nm];uv=(uv-lo)/(hi-lo)*sz+L0
        else:x,y,ww,hh=lay[nm];sc=min(ww/(hi-lo)[0],hh/(hi-lo)[1]);bx[nm]=(sc,np.array([x,y]),(hi-lo)*sc);uv=(uv-lo)*sc+[x,y]
        if nm=='hand':p,ff,tt,w,uv,sr=cc(p,ff,tt,w,uv);src=src[sr]
        P.append(p);F.append(ff+np_);T.append(tt+nu);Wt.append(w);UV.append(uv);SRC.append(src);reg+=[(nm,s)]*len(ff);np_+=len(p);nu+=len(uv)
    P=np.vstack(P);F=np.vstack(F);T=np.vstack(T);Wt=np.vstack(Wt);UV=np.vstack(UV);SRC=np.concatenate(SRC);tri=lambda q:np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]);rg=np.array([a+b for a,b in reg])
    # points that lie on each other share their normal
    ky=np.round(P*20000).astype(int);_,wd=np.unique(ky,axis=0,return_inverse=True);wd=wd.ravel();Pw=np.zeros((wd.max()+1,3));Pw[wd]=P;N=vnorm(Pw,wd[tri(F)])[wd]
    return dict(B=B,P=P,F=F,T=T,W=Wt,UV=UV,SRC=SRC,N=N,rg=rg,sk=sk,tri=tri)
def paint(g,D,Q=1024):
    "height in millimeters, color marks: palm and nails"
    B=D['B'];F,T=D['tri'](D['F']),D['tri'](D['T']);rg=np.concatenate([D['rg'],D['rg']]);k=np.array([a[-1]=='L' for a in rg]);F,T=F[k],T[k];tid=np.full((Q,Q),-1,np.int64);bc=np.zeros((Q,Q,3));raster(D['UV']*Q,T,Q,tid,bc);ok=tid>=0;t=np.maximum(tid,0);p=(D['P'][F[t]]*bc[...,None]).sum(2);n=nrm((D['N'][F[t]]*bc[...,None]).sum(2));w=lambda q:(D['W'][:,[B.ix[x] for x in B.ix if any(z in x for z in q)]].sum(1)[F[t]]*bc).sum(2)
    h=np.zeros((Q,Q));mark=np.zeros((Q,Q));red=np.zeros((Q,Q));J=lambda x:B.j('L '+x);mm=1000.;hd=w(('Hand','Finger'))
    wr=J('Hand');mc=[J('Finger%d'%i) for i in range(5)];ac=nrm((mc[1]-mc[4])[None])[0];up=(mc[1]+mc[2]+mc[3]+mc[4])/4-wr;L=np.linalg.norm(up);up/=L;ac=nrm((ac-up*(ac@up))[None])[0];dr=np.cross(up,ac);dr*=np.sign(dr@np.array([.75,.55,0.1])) # to the back of the hand
    rl=p-wr;a,b,c=(rl@ac)*mm,(rl@up)*mm,(rl@dr)*mm;palm=np.clip(-(n@dr)*1.6+.15,0,1)*np.clip((hd-.55)/.3,0,1);back=np.clip((n@dr)*1.6-.05,0,1);rng=np.random.default_rng(5);noise=lambda l,s:exp.noise(Q,l,s);wob=noise(26,3)*.55
    G=lambda d,s:np.exp(-(d/s)**2)
    for i in range(5):
        j=[J('Finger%d'%i),J('Finger%d1'%i),J('Finger%d2'%i)];fw=w(('L Finger%d'%i,));e2=nrm((j[2]-j[1])[None])[0]
        q=D['P'][(D['W'][:,B.ix['L Finger%d2'%i]]>.6)];tl=((q-j[2])@e2).max();tip=j[2]+e2*tl
        # the finger's own back: away from the way it bends
        axf=nrm((ac-e2*(ac@e2))[None])[0] if i else nrm(np.cross(e2,nrm(((mc[1]+mc[2])/2-j[1])[None])[0])[None])[0];fd=np.cross(e2,axf);fd*=np.sign(fd@dr) if i else np.sign(fd@(dr*.6+ac*.8));sd=np.cross(fd,e2)
        for jn,(jt,ln,dl) in enumerate(((j[0],(17.,20.),.55),(j[1],(-1.2,1.2),.6),(j[2],(0.,),.5))):
            if i==0 and jn==0:continue
            ax=nrm(((j[min(jn+1,2)] if jn<2 else tip)-jt)[None])[0];s_=((p-jt)@ax)*mm;pf=np.clip(-(n@fd)*2+.2,0,1)
            for o in ln:h-=dl*G(s_-o+wob*.8+.0016*0,.42)*pf*np.clip((fw-.35)/.2,0,1)
        for jn,(jt,of,dl) in enumerate(((j[1],(-6.2,-4.4,-2.7,-1.0,.8,2.6,4.4,6.),.30),(j[2],(-3.2,-1.6,0.,1.5,3.0),.20))):
            s_=((p-jt)@(nrm(((j[2] if jn==0 else tip)-jt)[None])[0]))*mm;x_=((p-jt)@sd)*mm;bf=np.clip((n@fd)*2-.2,0,1)*np.clip((fw-.6)/.2,0,1)
            for q_,o in enumerate(of):h-=dl*G(s_-o-.018*x_*x_*np.sign(o+.1)*.6+wob*.7+np.sin(x_*.9+q_*2)*.18,.36)*bf*(1-.05*abs(x_)).clip(0,1)
            red+=G(s_,7)*bf*.6
            h+=.35*G(s_,5.5)*bf
        # the nail
        s_=((p-tip)@e2)*mm;x_=((p-tip)@sd)*mm;wn=(5.6 if i==0 else (0,4.9,5.1,4.8,3.9)[i])*(1 if g=='male' else .88);ln=(11.5 if i==0 else (0,10.4,10.8,10.2,8.6)[i])*(1 if g=='male' else 1.0);s0=-ln-1.2;up_=np.clip((n@fd)*3-.55,0,1)*np.clip((fw-.6)/.2,0,1)
        sq=np.maximum(0,1-((s_-(s0+ln*.40))/(ln*.40))**2*(s_<s0+ln*.40));wd=wn*np.sqrt(sq);inn=np.clip((wd-abs(x_))/.45+.5,0,1)*np.clip((s_-s0)/.4,0,1)*np.clip((-.35-s_)/.35+.5,0,1)*(up_>.05);rim=G(np.minimum(abs(wd-abs(x_)),9),.5)*(s_>s0)*(s_<-1)*(up_>.05)*(abs(x_)<wn+1.4);h-=.38*rim;h+=.10*inn;mark=np.maximum(mark,inn*np.clip(1-.18*G(s_-s0-1.4,1.5),0,1));tipw=inn*np.clip((s_+1.6)/.5,0,1);mark=np.where(tipw>.4,.90,mark);red+=.7*G(s_+4,9)*np.clip((fw-.6)/.2,0,1)*(1-inn)
        if i:
            # the tendon on the back of the hand
            jt=mc[i];d=jt-wr*1.;d=d-0;ln_=np.linalg.norm(d);d/=ln_;s_=((p-wr)@d);x_=np.linalg.norm(np.cross(p-wr,d),axis=-1)*mm*np.sign((p-wr)@np.cross(dr,d));h+=.75*G(x_,2.1)*back*np.clip(s_/ln_*1.4-.25,0,1)*np.clip((1.06-s_/ln_)/.1,0,1)*(hd>.6);h+=1.1*np.exp(-(((p-jt)**2).sum(-1)*mm*mm)/55.)*back;red+=.8*np.exp(-(((p-jt)**2).sum(-1)*mm*mm)/90.)*back
    # the lines of the palm
    W_=np.linalg.norm(mc[1]-mc[4])*mm;L_=L*mm;ca=((mc[1]+mc[4])/2-wr)@ac*mm;U=(a-ca)/W_;Vv=b/L_
    for pts,dp in((((.62,.93),(.35,.80),(-.1,.72),(-.62,.70)),.55),(((.64,.74),(.3,.66),(-.1,.54),(-.5,.44)),.60),(((.62,.76),(.28,.62),(.08,.38),(.14,.08)),.65)):
        c_=exp.gar.curve(*pts,n=60);d=np.full((Q,Q),9.)
        for q0,q1 in zip(c_[:-1],c_[1:]):e=q1-q0;tt=np.clip(((U-q0[0])*e[0]*W_**2+(Vv-q0[1])*e[1]*L_**2)/(e[0]**2*W_**2+e[1]**2*L_**2),0,1);d=np.minimum(d,np.hypot((U-q0[0]-tt*e[0])*W_,(Vv-q0[1]-tt*e[1])*L_))
        h-=dp*G(d+wob*.15,.55)*palm*(b<L_*1.02)
    # wrist lines and veins
    s_=((p-wr)@up)*mm
    for o in(-9.,-15.):h-=.30*G(s_-o+wob,.5)*np.clip(-(n@dr)*2,0,1)*(hd>.05)
    fa=J('Forearm');d=nrm((wr-fa)[None])[0]
    for x0,x1,x2,sd_ in((-9,2,9,1),(8,3,-8,2),(0,-9,-3,3),(14,10,16,4)):s_=((p-wr)@d)*mm;x_=((p-wr)@ac)*mm;cx=np.interp(s_,[-150,-60,0,70],[x0*1.6,x0,x1,x2])+np.sin(s_*.07+sd_)*2.2;h+=(.42 if g=='male' else .16)*G(x_-cx,1.35)*np.clip((n@dr)*2,0,1)*np.clip((s_+170)/40,0,1)*np.clip((66-s_)/14,0,1)
    # soft skin everywhere: pores and small unevenness
    h+=.035*noise(3.2,8)+.05*noise(9,9)*(hd>.3)+.12*noise(34,10)
    # toes
    for i in range(1):pass
    return h,mark,palm,np.clip(red,0,1),ok,tid,bc,p
def write(g,Q=1024):
    D=build(g,Q);h,mark,palm,red,ok,tid,bc,p=paint(g,D,Q);F,T=D['tri'](D['F']),D['tri'](D['T']);rg=np.concatenate([D['rg'],D['rg']]);k=np.array([a[-1]=='L' for a in rg]);Fl,Tl=F[k],T[k]
    # millimeters of height per millimeter along the sheet
    P=D['P'];U=D['UV']*Q;a,b,c=Fl.T;ua,ub,uc=Tl.T;e1,e2=P[b]-P[a],P[c]-P[a];d1,d2=U[ub]-U[ua],U[uc]-U[ua];dt=d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0];dt=np.where(abs(dt)<1e-9,1e-9,dt);tu=np.linalg.norm((e1*d2[:,1:2]-e2*d1[:,1:2])/dt[:,None],axis=1)*1000;tv=np.linalg.norm((e2*d1[:,0:1]-e1*d2[:,0:1])/dt[:,None],axis=1)*1000;t=np.maximum(tid,0);su,sv=ndimage.gaussian_filter(np.where(ok,tu[t],1.),2),ndimage.gaussian_filter(np.where(ok,tv[t],1.),2)
    ds,ii=ndimage.distance_transform_edt(~ok,return_indices=True);fill=lambda a:a[ii[0],ii[1]];hf=fill(h);sm=ndimage.gaussian_filter(hf,.5);gx=(np.roll(sm,-1,1)-np.roll(sm,1,1))/2/np.maximum(fill(su),.05);gy=(np.roll(sm,-1,0)-np.roll(sm,1,0))/2/np.maximum(fill(sv),.05);nx,ny=np.clip(-gx*.9,-.8,.8),np.clip(-gy*.9,-.8,.8)
    cav=np.clip(.72+ (sm-ndimage.gaussian_filter(sm,3.))*.55-.10*0,0,1);col=np.where(fill(mark)>.55,.80+.2*fill(mark),np.clip(fill(palm)*.42+fill(red)*.12,0,.56));im=np.zeros((2*Q,2*Q),np.float32)
    for r,cc_,a_,bg in((0,0,nx*.5+.5,.5),(0,1,ny*.5+.5,.5),(1,0,cav,.72),(1,1,col,0)):im[r*Q:(r+1)*Q,cc_*Q:(cc_+1)*Q]=np.where(ds>8,bg,a_)
    im8=np.clip(im*255+.5,0,255).astype(np.uint8);cv2.imwrite(f'/home/claude/work/v9/s/skin_{g}.png',im8);web=cv2.imencode('.webp',im8,[cv2.IMWRITE_WEBP_QUALITY,84])[1].tobytes()
    # points for the app
    F,T=D['F'],D['T'];key=F.astype(np.int64)*(len(D['UV'])+1)+T;u,iv=np.unique(key,return_inverse=True);iv=iv.reshape(F.shape);pi=u//(len(D['UV'])+1);ti=u%(len(D['UV'])+1);tr=np.concatenate([iv[:,[0,1,2]],iv[:,[0,2,3]]]);tr=tr[(tr[:,0]!=tr[:,1])&(tr[:,1]!=tr[:,2])&(tr[:,0]!=tr[:,2])]
    si,sw=exp.top4(D['W'][pi]);bn=sorted(set(si[sw>0].ravel().tolist()));mp={b:i for i,b in enumerate(bn)};si=np.vectorize(lambda b:mp.get(b,0))(si);nm=list(D['B'].ix);inv=np.full(len(D['B'].v),0);inv[D['sk']]=np.arange(len(D['sk']))
    def pk(a,delta=False):
        a=np.asarray(a);a=a.reshape(len(a),-1);o=b''
        for c in range(a.shape[1]):
            v=a[:,c].astype(np.int64)
            if delta:v=np.diff(np.concatenate([[0],v]))
            v=v&0xffff if a.dtype.itemsize>1 else v&0xff;o+=bytes((v&255).astype(np.uint8)) if a.dtype.itemsize==1 else bytes((v&255).astype(np.uint8))+bytes((v>>8).astype(np.uint8))
        return o
    fd=tr.astype(int).ravel();dl=np.diff(np.concatenate([[0],fd]));fz=((dl<<1)^(dl>>31)).astype(np.uint16);assert len(u)<65536
    raw=[pk(np.round(P[pi]*SC).astype(np.int16),1),pk(np.round(D['N'][pi]*127).astype(np.int8)),pk(np.round(D['UV'][ti]*65535).astype(np.uint16),1),pk(si.astype(np.uint8)),pk(sw.astype(np.uint8)),pk(inv[D['SRC'][pi]].astype(np.uint16)[:,None],1),pk(fz[:,None])]
    # the standing pose the clothes were hung in
    st=D['B'] ;M=exp.body(g)[2];hd=dict(v=len(u),t=len(tr),b=[nm[b] for b in bn],cv=len(D['sk']),web=len(web),M={nm[i]:[round(float(x),5) for x in M[i][:3,:4].ravel()] for i in range(len(nm)) if abs(M[i]-np.eye(4)).max()>1e-6});hj=json.dumps(hd,separators=(',',':')).encode();rw=len(hj).to_bytes(4,'little')+hj+b''.join(raw);c=zlib.compressobj(9,zlib.DEFLATED,-15);df=c.compress(rw)+c.flush();fn=f'{g[0]}_skin';os.makedirs(OUT,exist_ok=True);open(OUT+fn+'.js','w').write(f'PACK["{fn}"]="{base64.b64encode(len(df).to_bytes(4,"little")+df+web).decode()}"');print(fn,'points',len(u),'triangles',len(tr),'mesh %dK picture %dK'%(len(df)//1024,len(web)//1024))
    return D
if __name__=='__main__' and 'info' not in sys.argv:
    for g in('male','female'):write(g)
