# can simple measurements of the picture (noise, colors, spectrum) help the open detector with small, compressed pictures? honest test: train on some AI makers, test on another one
import sys,random,numpy as np,jax,jax.numpy as jnp,io;sys.path.insert(0,'/home/claude/work/v6/tools')
from safe_eval import *
from scipy.ndimage import median_filter
@jax.jit
def feat(x):
    y=hh(x);y=jax.image.resize(y,(x.shape[0],3,256,256),'bilinear');y=jax.nn.relu(bn(cv(y,'conv1',2,1),'bn1'));y=jax.lax.reduce_window(y,-jnp.inf,jax.lax.max,(1,1,3,3),(1,1,2,2),((0,0),(0,0),(1,1),(1,1)))
    for i in range(3):y=bot(y,f'layer1.{i}',1,i==0)
    for i in range(4):y=bot(y,f'layer2.{i}',2 if i==0 else 1,i==0)
    y=y.mean((2,3));return y,jax.nn.softmax(y@M['fc1.weight'].T+M['fc1.bias'])[:,1]
W=np.outer(np.hanning(256),np.hanning(256));fy,fx=np.mgrid[-128:128,-128:128];RR=np.hypot(fx,fy);BINS=[RR>=a for a in np.linspace(4,128,25)[:-1]];BM=[(RR>=a)&(RR<b) for a,b in zip(np.linspace(4,128,25)[:-1],np.linspace(4,128,25)[1:])]
def hand(a):# a: 3,256,256 in 0..1
    o=[];g=a.mean(0);F=np.abs(np.fft.fftshift(np.fft.fft2((g-g.mean())*W)))**2;p=np.array([np.log(F[m].mean()+1e-9) for m in BM]);o+=list(p-p[:4].mean());R=[c-median_filter(c,3) for c in a];
    for r in R:s=r.std()+1e-6;o+=[np.log(s),((r/s)**4).mean()**.25,np.abs(r).mean()/s]
    o+=[np.corrcoef(R[0].ravel(),R[1].ravel())[0,1],np.corrcoef(R[1].ravel(),R[2].ravel())[0,1],np.corrcoef(R[0].ravel(),R[2].ravel())[0,1]]
    d=a[0]-a[1];e=a[2]-a[1];o+=[np.log((d-median_filter(d,3)).std()+1e-6),np.log((e-median_filter(e,3)).std()+1e-6)]
    r=R[1];o+=[np.corrcoef(r[:,:-1].ravel(),r[:,1:].ravel())[0,1],np.corrcoef(r[:,:-2].ravel(),r[:,2:].ravel())[0,1],np.corrcoef(r[:-1].ravel(),r[1:].ravel())[0,1]]
    b=g.reshape(32,8,32,8);v=b.var((1,3)).ravel();o+=[np.log(np.percentile(v,q)+1e-7) for q in(5,20,50,80)];n=np.array([x.std() for x in R[1].reshape(32,8,32,8).transpose(0,2,1,3).reshape(-1,64)]);l=b.mean((1,3)).ravel();k=np.argsort(v)[:300];o+=[np.log(np.median(n[k])+1e-6),np.corrcoef(l[k],n[k])[0,1] if l[k].std()>1e-4 else 0]
    return np.nan_to_num(np.array(o,np.float32))
def aug(im,rg):
    im=im.convert('RGB');w,h=im.size;s=rg.choice([1,1,.75,.5,rg.uniform(.45,1)]);s=max(s,262/min(w,h))
    if s<1:im=im.resize((int(w*s),int(h*s)),rg.choice([Image.BICUBIC,Image.LANCZOS,Image.BILINEAR]))
    b=io.BytesIO();im.save(b,'JPEG',quality=rg.randint(72,96));return Image.open(io.BytesIO(b.getvalue()))
A='/home/claude/assets/';SRC={'home':(A+'clothing',0,700),'web':(A+'ai/EliSchwartz_imagenet-sample-images',0,700),'luma':(A+'luma',0,350),'sylius':(A+'sylius/Sylius-2.0/src/Sylius/Bundle/CoreBundle',1,240),'gpt4o':(A+'ai/jamez-bondos_awesome-gpt4o-images',1,240),'nano':(A+'ai/PicoTrex_Awesome-Nano-Banana-images',1,260)}
rg=random.Random(3);X=[];Y=[];Z=[];G=[]
for k,(p,y,n) in SRC.items():
    f=files(p);rg.shuffle(f);C=[];ids=[];c=0
    for i,x in enumerate(f):
        if c>=n:break
        try:
            im=Image.open(x);im.load()
            if min(im.size)<256:continue
            c+=1
            for r in range(4 if y else 2):
                j=aug(im,rg);a=np.asarray(j.convert('RGB'));h,w=a.shape[:2];yy,xx=rg.randint(0,h-256),rg.randint(0,w-256);C.append(a[yy:yy+256,xx:xx+256].transpose(2,0,1)/255.);ids.append(i)
        except Exception as e:pass
    s=[]
    ft=[]
    for i in range(0,len(C),25):
        b=np.array(C[i:i+25],np.float32);q=len(b);b=np.concatenate([b,np.zeros((25-q,3,256,256),np.float32)]) if q<25 else b;u,v=feat(b);ft+=list(np.asarray(u)[:q]);s+=list(np.asarray(v)[:q])
    H=np.array([hand(a) for a in C]);X.append(np.hstack([np.array(ft),H,np.array(s)[:,None]]));Y+=[y]*len(C);Z+=[k]*len(C);G+=ids;print(k,c,len(C),'safe>.5: %.2f'%(np.array(s)>.5).mean(),flush=True)
X=np.vstack(X);np.savez('/home/claude/work/v6/tmp/det.npz',X=X,Y=np.array(Y),Z=np.array(Z),G=np.array(G))
