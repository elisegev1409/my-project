# the free body put onto the bones our people already have: one man, one woman, in the resting pose the app uses
import sys;sys.path.insert(0,'/home/claude/work/v9/g9')
import numpy as np,mh,pp,json
MAP={}
def m(rb,*l):
    for x in l:MAP[x]=rb
m('Pelvis','root','pelvis.L','pelvis.R','spine05');m('Spine','spine04');m('Spine1','spine03');m('Spine2','spine02','spine01','breast.L','breast.R');m('Neck','neck01','neck02','neck03')
for s in'LR':
    m(s+' Clavicle','clavicle.'+s,'shoulder01.'+s);m(s+' UpperArm','upperarm01.'+s,'upperarm02.'+s);m(s+' Forearm','lowerarm01.'+s,'lowerarm02.'+s);m(s+' Hand','wrist.'+s,*[f'metacarpal{i}.{s}' for i in(1,2,3,4)])
    for f in range(5):
        for j,x in enumerate(('','1','2')):m(f'{s} Finger{f}{x}',f'finger{f+1}-{j+1}.{s}')
    m(s+' Thigh','upperleg01.'+s,'upperleg02.'+s);m(s+' Calf','lowerleg01.'+s,'lowerleg02.'+s);m(s+' Foot','foot.'+s);m(s+' Toe0',*[f'toe{i}-{j}.{s}' for i in range(1,6) for j in(1,2,3)])
# where each of our bones begins and ends, and the same on the free body
def segs(B,J,ix):
    S={};j=lambda k:J[ix[k]]
    def a(rb,h,t,H,T_):S[rb]=(np.array(h),np.array(t),np.array(H),np.array(T_))
    H=lambda b:B[b][0]
    a('Pelvis',(H('upperleg01.L')+H('upperleg01.R'))/2,H('spine03'),(j('L Thigh')+j('R Thigh'))/2,j('Spine1'))
    a('Spine',(H('upperleg01.L')+H('upperleg01.R'))/2,H('spine03'),(j('L Thigh')+j('R Thigh'))/2,j('Spine1'))
    sh=(H('upperarm01.L')+H('upperarm01.R'))/2;SH=(j('L UpperArm')+j('R UpperArm'))/2
    a('Spine1',H('spine03'),sh,j('Spine1'),SH);a('Spine2',H('spine03'),sh,j('Spine1'),SH)
    hu=np.array([0,.055 if len(ix) and J[ix['Head']][1]>1.55 else .045,0]);a('Neck',sh,H('head'),SH,j('Head')+hu);a('Head',H('head'),H('head')+[0,.1,0],j('Head')+hu,j('Head')+hu+[0,.1,0])
    for s in'LR':
        a(s+' Clavicle',H('clavicle.'+s),H('upperarm01.'+s),j(s+' Clavicle'),j(s+' UpperArm'));a(s+' UpperArm',H('upperarm01.'+s),H('lowerarm01.'+s),j(s+' UpperArm'),j(s+' Forearm'));a(s+' Forearm',H('lowerarm01.'+s),H('wrist.'+s),j(s+' Forearm'),j(s+' Hand'))
        a(s+' Hand',H('wrist.'+s),H('finger3-1.'+s),j(s+' Hand'),j(s+' Finger2'))
        for f in range(5):
            for x,(p,q) in enumerate(((1,2),(2,3))):a(f'{s} Finger{f}'+('','1')[x],H(f'finger{f+1}-{p}.{s}'),H(f'finger{f+1}-{q}.{s}'),j(f'{s} Finger{f}'+('','1')[x]),j(f'{s} Finger{f}'+('1','2')[x]))
            h=H(f'finger{f+1}-3.{s}');t=B[f'finger{f+1}-3.{s}'][1];a0,b0=S[f'{s} Finger{f}1'][2:];d=(b0-a0);d/=np.linalg.norm(d);a(f'{s} Finger{f}2',h,t,j(f'{s} Finger{f}2'),j(f'{s} Finger{f}2')+d*np.linalg.norm(t-h))
        a(s+' Thigh',H('upperleg01.'+s),H('lowerleg01.'+s),j(s+' Thigh'),j(s+' Calf'));a(s+' Calf',H('lowerleg01.'+s),H('foot.'+s),j(s+' Calf'),j(s+' Foot'))
        f0=H('foot.'+s);t0=np.mean([H(f'toe{i}-1.{s}') for i in(1,2,3)],0);F0=j(s+' Foot');T0=j(s+' Toe0').copy();T0[1]=t0[1]-f0[1]+F0[1] if 0 else .03
        a(s+' Foot',f0,t0,F0,T0);a(s+' Toe0',t0,t0+(t0-f0)*[1,0,1],T0,T0+(T0-F0)*[1,0,1])
    return S
def rot(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
# pulls the free body to the surface our people already have, softly
def near(P,N,q,parts,rng=.09):
    from scipy.spatial import cKDTree
    hg={x[0]:x for x in q['h']['g']};T=[]
    for k in parts:T.append(q['f'][hg[k][1]//3:(hg[k][1]+hg[k][2])//3])
    f=np.concatenate(T);a,b,c=q['v'][f[:,0]],q['v'][f[:,1]],q['v'][f[:,2]];u=np.array([[1/3,1/3,1/3],[.6,.2,.2],[.2,.6,.2],[.2,.2,.6],[.05,.475,.475],[.475,.05,.475],[.475,.475,.05]]);p=np.concatenate([x[0]*a+x[1]*b+x[2]*c for x in u]);n=np.cross(b-a,c-a);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12;n=np.tile(n,(len(u),1))
    nn=q['n'][f].mean(1);s=np.sign((nn*n[:len(f)]).sum(1));n*=np.tile(s,len(u))[:,None]
    d,i=cKDTree(p).query(P,k=24,distance_upper_bound=rng);i[i==len(p)]=0;ok=np.isfinite(d);dt=(n[i]*N[:,None]).sum(2);sc=d+np.where(dt>.45,0,1)+np.where(ok,0,9);j=sc.argmin(1);r=np.arange(len(P));return p[i[r,j]],n[i[r,j]],sc[r,j]<rng
def vn(v,f):
    a,b,c,d=v[f[:,0]],v[f[:,1]],v[f[:,2]],v[f[:,3]];m=np.cross(c-a,d-b);n=np.zeros_like(v)
    for k in range(4):np.add.at(n,f[:,k],m)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def register(v,f,R,ix,J,g,used):
    import scipy.sparse as sp;from scipy.sparse.linalg import splu
    q=pp.load(13 if g=='female' else 16);n0=len(v);re=-np.ones(n0,int);re[used]=np.arange(len(used));F=re[f];V=v[used].copy();W=R[used];n=len(V)
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);e=np.unique(np.sort(e,1),axis=0);A=sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n));A=A+A.T;L=sp.diags(np.asarray(A.sum(1)).ravel())-A
    w=lambda *k:sum(W[:,ix[x]] for x in k);y=V[:,1];hd=w('Head');fi=sum(W[:,i] for k,i in ix.items() if 'Finger' in k);hand=w('L Hand','R Hand')+fi;foot=w('L Foot','R Foot','L Toe0','R Toe0');leg=w('L Thigh','R Thigh','L Calf','R Calf');arm=w('L Forearm','R Forearm');neck=w('Neck')
    for it,(lam,rng) in enumerate(((60,.10),(25,.08),(10,.06),(5,.05),(3,.04))):
        N=vn(V,F);p,nn,ok=near(V,N,q,['body'],rng);y=V[:,1];off=np.full(n,.007 if g=='male' else .004);off[arm>.35]=0
        if g=='female':off[(leg>.5)&(y<.72)]=0
        k=ok.astype(float)*np.clip(1-hd*3,0,1)*np.clip(1-hand*2,0,1)*np.clip(1-foot*2,0,1)*np.clip(1-neck*2.2,0,1)
        if g=='male':k*=np.clip(1-leg*3,0,1);k*=(y>.95)
        else:k*=np.where((leg>.2)&(y>.70),0,1)
        T=p-nn*off[:,None]
        # the neck follows the neck of the head
        p2,n2,o2=near(V,N,q,['head'],rng);kn=o2*np.clip(neck*2-.2,0,1)*(1-np.clip(hd*2,0,1));T=np.where((kn>.05)[:,None],p2-n2*.0025,T);k=np.maximum(k*(kn<=.05),kn)
        # hands, feet and the rest hold on to where they are
        h=np.where(hand>.5,.5,0)+np.where(foot>.5,.8,0)+(np.where((leg>.4)&(y<.8),.15,0) if g=='male' else 0)
        S=sp.diags(k+h+1e-4)+lam*L*.25;D=splu(S.tocsc()).solve(k[:,None]*(T-V));V=V+D
    print(g,'moved',np.abs(V-v[used]).mean().round(4),np.linalg.norm(V-v[used],axis=1).max().round(3));o=v.copy();o[used]=V;return o
def build(g,girth=1.0,**k):
    v,vt,F,FT,G=mh.body(g,**k);b=F[G['body']];bt=FT[G['body']];used=np.unique(b);B=mh.bones(v);names,W=mh.weights()
    p=pp.load(3 if g=='male' else 0);ix=p['ix'];J=p['J'];S=segs(B,J,ix);nb=len(ix);R=np.zeros((len(v),nb),np.float32)
    for i,n in enumerate(names):R[:,ix[MAP.get(n,'Head')]]+=W[:,i]
    R/=np.maximum(R.sum(1,keepdims=True),1e-6)
    # overall size from the length of the legs and the torso
    size=(J[ix['Neck']][1]-J[ix['L Foot']][1])/(B['neck01'][0][1]-B['foot.L'][0][1]);out=np.zeros_like(v);wt=np.zeros(len(v))
    for n,(h,t,H,T_) in S.items():
        w=R[:,ix[n]]
        if w.max()<=0:continue
        d=(t-h);l=np.linalg.norm(d);d/=l;Rm=rot(t-h,T_-H);sl=np.linalg.norm(T_-H)/l;q=v-h;al=(q@d)[:,None]*d;pe=q-al;gi=size*girth if 'Finger' not in n and 'Hand' not in n else (sl*.5+size*.5);
        x=(al*sl+pe*gi)@Rm.T+H;out+=w[:,None]*x;wt+=w
    out[wt>0]/=wt[wt>0][:,None]
    out=register(out,F[G['body']],R,ix,J,g,used)
    # stand on the ground
    fl=out[used][:,1].min();print(g,'size',round(size,3),'floor',fl.round(4),'top',out[used][:,1].max().round(3))
    ft=np.maximum(0,1-(out[:,1]-fl)/.09)[:,None];out[:,1:2]-=ft*fl
    re=-np.ones(len(v),int);re[used]=np.arange(len(used));return dict(v=out[used],f=re[b],W=R[used],vt=vt,ft=bt,ix=ix,J=J,S=S,p=p,src=used)
if __name__=='__main__':
    import rend
    for g,k in(('male',dict(muscle=.22)),('female',dict(muscle=.12,weight=-.12))):
        b=build(g,**k);np.savez(f'body_{g}.npz',v=b['v'],f=b['f'],W=b['W'],vt=b['vt'],ft=b['ft'],J=b['J'],names=np.array(list(b['ix'])),src=b['src'])
        q=b['p'];hg={x[0]:x for x in q['h']['g']};hf=q['f'][hg['head'][1]//3:(hg['head'][1]+hg['head'][2])//3];bf=q['f'][:hg['body'][2]//3]
        rend.clear();rend.mesh('b',b['v'],b['f'],(.62,.42,.33),.5);rend.mesh('h',q['v'],hf,(.3,.45,.7),.6);rend.shot(f'/home/claude/work/v9/s/fit_{g}.png',(0,1.0,4.3),(0,.93,0),620,900,26,12)
        rend.mesh('c',q['v']+[1.25,0,0],bf,(.4,.6,.4),.6);rend.shot(f'/home/claude/work/v9/s/fits_{g}.png',(3.6,1.1,.9),(.3,1.0,0),620,900,30,12)
