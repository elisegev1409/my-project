# body coordinates for every person: where on the body each bit of cloth is, so light lines can follow it
from rb import *
import numpy as np, os, cv2
from PIL import Image
CACHE='/home/claude/work/limb';os.makedirs(CACHE,exist_ok=True)
def region(d):
    if any(k in d for k in('Foot','Toe')):return 3
    if any(k in d for k in('Thigh','Calf')):return 2
    if any(k in d for k in('UpperArm','Forearm','ForeArm','Hand','Finger','ForeTwist','UpArmTwist')):return 1
    if 'Head' in d or any(k in d for k in('Eye','Lip','Mouth','Brow','Cheek','Jaw','Nose')):return 4
    return 0
def limbs(arm,o):
    m=o.data;names=[g.name for g in o.vertex_groups];nv=len(m.vertices)
    W=np.array([o.matrix_world@v.co for v in m.vertices]);R3=o.matrix_world.to_3x3().inverted().transposed();N=np.array([(R3@v.normal).normalized() for v in m.vertices])
    dom=[];
    for v in m.vertices:
        g=max(v.groups,key=lambda g:g.weight) if v.groups else None;dom.append(names[g.group] if g else '')
    reg=np.array([region(d) for d in dom]);J=lambda b:np.array(arm.matrix_world@arm.data.bones[b].head_local)
    s=np.zeros(nv);ca=np.ones(nv);sa=np.zeros(nv);zh=J('Bip01 Pelvis')[2]-.09;zn=J('Bip01 Neck')[2]+.02
    t=reg==0;zs=np.linspace(zh-.1,zn+.1,40);cy=[]
    for z in zs:
        k=t&(np.abs(W[:,2]-z)<.04);cy.append((W[k,1].min()+W[k,1].max())/2 if k.sum()>4 else np.nan)
    cy=np.array(cy);ok=~np.isnan(cy);cyf=np.interp(W[:,2],zs[ok],cy[ok]);s[t]=np.clip((W[t,2]-zh)/(zn-zh),-.2,1.2)
    an=np.arctan2(W[:,0],-(W[:,1]-cyf));ca[t]=np.cos(an[t]);sa[t]=np.sin(an[t])
    front=np.array([0,-1.,0])
    for S,sg in(('L',1),('R',-1)):
        for rg,js in((1,(f'Bip01 {S} UpperArm',f'Bip01 {S} Forearm',f'Bip01 {S} Hand')),(2,(f'Bip01 {S} Thigh',f'Bip01 {S} Calf',f'Bip01 {S} Foot')),(3,(f'Bip01 {S} Thigh',f'Bip01 {S} Calf',f'Bip01 {S} Foot'))):
            A,B,C=[J(j) for j in js];k=np.where((reg==rg)&np.array([f' {S} ' in d for d in dom]))[0]
            for i in k:
                p=W[i];best=None
                for (P0,P1,b0) in((A,B,0.),(B,C,.5)):
                    d=P1-P0;L=np.linalg.norm(d);d=d/L;u=np.dot(p-P0,d)/L;uc=np.clip(u,0 if b0 else -.4,1 if not b0 else 1.6);q=P0+d*uc*L;dist=np.linalg.norm(p-q)
                    if best is None or dist<best[0]:best=(dist,b0+uc*.5,d,p-q)
                _,s[i],d,r=best;out=np.array([sg,0,0.]) if rg>1 else np.cross(d,front)
                if rg==1 and out[2]<0:out=-out
                out=out-d*np.dot(out,d);out/=np.linalg.norm(out);f=front-d*np.dot(front,d);f/=np.linalg.norm(f);x,y=np.dot(r,out),np.dot(r,f);h=np.hypot(x,y)+1e-6;ca[i]=x/h;sa[i]=y/h
    pure=np.ones(nv);
    for e in m.edges:
        a,b=e.vertices
        if reg[a]!=reg[b]:pure[a]=pure[b]=0
    # welded copies at texture seams count as neighbours too
    key={};
    for i,w in enumerate(np.round(W,4)):key.setdefault(tuple(w),[]).append(i)
    for v in key.values():
        if len(v)>1 and min(pure[v])==0:pure[v]=0
    return dict(W=W,N=N,reg=reg,s=s,ca=ca,sa=sa,pure=pure,dom=np.array(dom))
def raster(o,L,mat,S=2048):
    m=o.data;uv=m.uv_layers[0].data;m.calc_loop_triangles();bi=[i for i,x in enumerate(m.materials) if mat in x.name][0]
    at=np.column_stack([L['W'],L['N'],L['s'],L['ca'],L['sa'],L['pure']]).astype(np.float32);out=np.zeros((S,S,10),np.float32);rg=np.full((S,S),255,np.uint8);isl=np.zeros((S,S),np.int32)
    par={}
    def fd(x):
        while par.setdefault(x,x)!=x:par[x]=par[par[x]];x=par[x]
        return x
    K=lambda l:(round(uv[l].uv[0],4),round(uv[l].uv[1],4));tr=[t for t in m.loop_triangles if t.material_index==bi]
    for t in tr:
        k=[K(l) for l in t.loops];r=fd(k[0]);par[fd(k[1])]=r;par[fd(k[2])]=r
    ids={};info={}
    for t in tr:
        p=np.array([(uv[l].uv[0]*S-.5,(1-uv[l].uv[1])*S-.5) for l in t.loops]);v=list(t.vertices);x0,y0=np.floor(p.min(0)).astype(int)-1;x1,y1=np.ceil(p.max(0)).astype(int)+1;x0,y0=max(0,x0),max(0,y0);x1,y1=min(S-1,x1),min(S-1,y1)
        if x1<x0 or y1<y0:continue
        den=(p[1,1]-p[2,1])*(p[0,0]-p[2,0])+(p[2,0]-p[1,0])*(p[0,1]-p[2,1])
        if abs(den)<1e-9:continue
        Y,X=np.mgrid[y0:y1+1,x0:x1+1];a=((p[1,1]-p[2,1])*(X-p[2,0])+(p[2,0]-p[1,0])*(Y-p[2,1]))/den;b=((p[2,1]-p[0,1])*(X-p[2,0])+(p[0,0]-p[2,0])*(Y-p[2,1]))/den;c=1-a-b;e=-1.2/max(4,np.sqrt(abs(den)));k=(a>=e)&(b>=e)&(c>=e)
        if not k.any():continue
        val=a[k][:,None]*at[v[0]]+b[k][:,None]*at[v[1]]+c[k][:,None]*at[v[2]];out[Y[k],X[k]]=val;q=[L['reg'][i] for i in v];rg[Y[k],X[k]]=max(set(q),key=q.count);g=ids.setdefault(fd(K(t.loops[0])),len(ids)+1);isl[Y[k],X[k]]=g
        z=info.setdefault(g,np.zeros(6));
        for i,r_ in zip(v,q):
            z[r_]+=t.area/3
            if any(x in str(L['dom'][i]) for x in('Hand','Finger')):z[5]+=t.area/3
    return out,rg,isl,info
def data(name,S=2048):
    f=f'{CACHE}/{name}.npz'
    if os.path.exists(f):
        z=np.load(f,allow_pickle=True);return {k:z[k] for k in z.files}
    arm,me=load(name);o=me[0];L=limbs(arm,o);M,rg,isl,info=raster(o,L,'body',S)
    T=f'{R}Avatars/Adults/{name}/Textures/';col=np.asarray(Image.open(glob.glob(T+'*_body_color.tga')[0]).convert('RGB').resize((S,S),Image.LANCZOS)).astype(np.float32)/255
    hd=np.asarray(Image.open(glob.glob(T+'*_head_color.tga')[0]).convert('RGB').resize((500,500))).astype(np.float32)/255;sk=np.median(hd[170:215,215:285].reshape(-1,3),0)
    top,bot,det=masks(name,col,sk,M,rg,isl,info)
    r=dict(M=M.astype(np.float16),rg=rg,top=top,bot=bot,det=det,col=(col*255).astype(np.uint8),s=L['s'],ca=L['ca'],sa=L['sa'],pure=L['pure'],reg=L['reg']);np.savez_compressed(f,**r);return r
def masks(name,A,sk,M,rg,isl,info):
    Lm=A@np.array([.3,.59,.11],np.float32);ls=float(sk@np.array([.3,.59,.11]));mx,mn=A.max(2),A.min(2);sat=(mx-mn)/(mx+1e-3);ch=A/(A.sum(2,keepdims=True)+1e-3);cs=sk/sk.sum()
    warm=(A[...,0]>A[...,1]*1.12)&(A[...,1]>A[...,2]*1.04);skin=(np.abs(ch-cs).sum(2)<.10)&(np.abs(Lm-ls)<(.34 if ls>.45 else .2))&warm
    if name=='Male_Adult_01':skin&=(A[...,0]>A[...,1]*1.2)
    if name in('Female_Adult_05','Female_Adult_11','Female_Adult_12','Male_Adult_12','Male_Adult_17','Male_Adult_18'):skin&=rg!=1
    skin&=~((rg==0)&(M[...,6]<(.55 if name=='Female_Adult_11' else .7)))
    if name in('Male_Adult_20','Male_Adult_12','Male_Adult_18','Female_Adult_05'):skin&=rg!=0
    skin=cv2.medianBlur((skin*255).astype(np.uint8),11)>127
    top=np.zeros(rg.shape,np.uint8);bot=top.copy()
    for g,z in info.items():
        k=isl==g;tot=z[:5].sum()
        if tot<.012 or z[5]>.45*tot:continue
        if name=='Female_Adult_11' and z[0]>.05:
            y=np.arange(rg.shape[0])[:,None]/rg.shape[0];lo=(y<.195)|(y>.818);q=k&~skin;bot[q&lo]=255;top[q&~lo]=255;continue
        fr=0. if name=='Female_Adult_11' and z[0]>.05 else skin[k].mean();c=int(np.argmax([z[0]+(z[1] if z[1]>z[2] else 0),0,z[2],z[3]+z[4]]))
        if z[3]+z[4]>.6*tot:continue
        arm=z[1]>.55*tot
        if fr>.8:continue
        q=k&(~skin) if fr>.06 else k
        if name=='Female_Adult_11':
            if c==0:
                y=np.arange(rg.shape[0])[:,None]/rg.shape[0];lo=(y<.195)|(y>.818);(bot.__setitem__(q&lo,255),top.__setitem__(q&~lo,255))
            continue
        if c==2 and not arm:bot[q]=255
        else:top[q]=255
    if name=='Male_Adult_12':top[(Lm>.62)&(sat<.16)&(top>0)]=0
    if name=='Female_Adult_05':
        B_=cv2.GaussianBlur(A,(0,0),6);blue=((B_[...,2]>B_[...,0]*1.03)&(top>0)).astype(np.uint8)*255;blue=cv2.morphologyEx(blue,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)));top[cv2.dilate(blue,np.ones((13,13)))>0]=0
    kr=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n));fin=[]
    for q in(top,bot):
        q=cv2.morphologyEx(q,cv2.MORPH_OPEN,kr(17));q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,kr(25));fin.append(q)
    def big(q):
        n,lb,st,_=cv2.connectedComponentsWithStats((q>127).astype(np.uint8));z=q.copy()
        for i in range(1,n):
            if st[i,4]<9000:z[lb==i]=0
        return z
    top,bot=big(fin[0]),big(fin[1])
    void=(rg==255).astype(np.uint8)*255
    shoe=((rg==3)&~skin&(top==0)&(bot==0)).astype(np.uint8)*255;shoe=cv2.morphologyEx(cv2.morphologyEx(shoe,cv2.MORPH_OPEN,kr(9)),cv2.MORPH_CLOSE,kr(15))
    for i,q in enumerate((top,bot)):
        g=cv2.dilate(q,kr(13));q[(void>0)&(g>0)]=255
    f=cv2.GaussianBlur(Lm,(0,0),40);r=np.clip((Lm+.06)/(f+.06),.35,1.75);k=.35 if name in('Male_Adult_01','Female_Adult_08','Male_Adult_09','Female_Adult_05','Male_Adult_17','Female_Adult_12') else 1.
    r=1+(r-1)*k;top=np.maximum(top,shoe);bot=np.maximum(bot,shoe);return cv2.GaussianBlur(top,(0,0),1.2),cv2.GaussianBlur(bot,(0,0),1.2),(r/1.75*255).astype(np.uint8)
if __name__=='__main__':
    import time
    P=['Female_Adult_17','Male_Adult_12','Female_Adult_12','Male_Adult_17','Female_Adult_05','Male_Adult_18','Female_Adult_11','Male_Adult_20','Female_Adult_08','Male_Adult_01','Female_Adult_01','Male_Adult_09','Male_Adult_06']
    o=Image.new('RGB',(7*300,4*300))
    for i,n in enumerate(P):
        t=time.time();r=data(n);M=r['M'].astype(np.float32);a=np.arctan2(M[...,8],M[...,7])/6.2832;ln=((np.abs(np.where(r['rg']==0,np.abs(a)-.085,a))<.012)&(M[...,9]>.9)&(r['rg']<3))
        im=np.stack([r['top'],r['bot'],(r['det']*.6).astype(np.uint8)],2);im[ln]=255;ring=(np.abs((M[...,6]*4)%1-.5)<.03)&(r['rg']<3)&(M[...,9]>.9);im[ring]=(255,255,0)
        o.paste(Image.fromarray(im).resize((300,300),Image.LANCZOS),((i%7)*300,(i//7)*600));o.paste(Image.fromarray(r['col']).resize((300,300)),((i%7)*300,(i//7)*600+300));print(n,round(time.time()-t,1),flush=True)
    o.save('masks.png')
