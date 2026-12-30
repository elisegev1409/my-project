import sys,glob,random,io,numpy as np,jax,jax.numpy as jnp;sys.path.insert(0,'/home/claude/work/v6/tools')
from safe_np import load
from PIL import Image
M=load()['model'];M={k:jnp.asarray(v) for k,v in M.items() if hasattr(v,'dtype')}
def bn(x,p):s=lambda k:M[p+'.'+k].reshape(1,-1,1,1);return (x-s('running_mean'))/jnp.sqrt(s('running_var')+1e-5)*s('weight')+s('bias')
def cv(x,p,st=1,pad=0):return jax.lax.conv_general_dilated(x,M[p+'.weight'],(st,st),[(pad,pad)]*2,dimension_numbers=('NCHW','OIHW','NCHW'))
def bot(x,p,st,down):
    y=jax.nn.relu(bn(cv(x,p+'.conv1'),p+'.bn1'));y=jax.nn.relu(bn(cv(y,p+'.conv2',st,1),p+'.bn2'));y=bn(cv(y,p+'.conv3'),p+'.bn3')
    if down:x=bn(cv(x,p+'.downsample.0',st),p+'.downsample.1')
    return jax.nn.relu(x+y)
def hh(x):# x: N,3,256,256
    p=jnp.pad(x,((0,0),(0,0),(2,2),(2,2)),mode='symmetric');a=p[:,:,0::2,0::2];b=p[:,:,0::2,1::2];c=p[:,:,1::2,0::2];d=p[:,:,1::2,1::2];return .5*(a-b-c+d)
@jax.jit
def net(x):
    y=hh(x);y=jax.image.resize(y,(x.shape[0],3,256,256),'bilinear');y=jax.nn.relu(bn(cv(y,'conv1',2,1),'bn1'));y=jax.lax.reduce_window(y,-jnp.inf,jax.lax.max,(1,1,3,3),(1,1,2,2),((0,0),(0,0),(1,1),(1,1)))
    for i in range(3):y=bot(y,f'layer1.{i}',1,i==0)
    for i in range(4):y=bot(y,f'layer2.{i}',2 if i==0 else 1,i==0)
    y=y.mean((2,3));z=y@M['fc1.weight'].T+M['fc1.bias'];return jax.nn.softmax(z)[:,1]
def crops(im,n=1):
    a=np.asarray(im.convert('RGB'));h,w=a.shape[:2]
    if min(h,w)<256:a=np.pad(a,((0,max(0,256-h)),(0,max(0,256-w)),(0,0)),mode='constant');h,w=a.shape[:2]
    P=[((h-256)//2,(w-256)//2)]
    if n>1:P+=[(int((h-256)*u),int((w-256)*v)) for u,v in((.2,.2),(.2,.8),(.8,.2),(.8,.8))][:n-1]
    return [a[y:y+256,x:x+256].transpose(2,0,1)/255. for y,x in P]
def run(L,n=1):
    X=[c for im in L for c in crops(im,n)];o=[]
    for i in range(0,len(X),25):
        b=np.array(X[i:i+25],np.float32);k=len(b);b=np.concatenate([b,np.zeros((25-k,3,256,256),np.float32)]) if k<25 else b;o+=list(np.asarray(net(b))[:k])
    return np.array(o).reshape(len(L),-1)
def files(p):return sorted(x for e in('jpg','jpeg','png','webp','JPEG','JPG') for x in glob.glob(p+'/**/*.'+e,recursive=True))
if __name__=='__main__':
    random.seed(1);A='/home/claude/assets/'
    S={'real home clothes':A+'clothing','real web photos':A+'ai/EliSchwartz_imagenet-sample-images','real shop (luma)':A+'luma','AI sylius':A+'sylius','AI gpt4o':A+'ai/jamez-bondos_awesome-gpt4o-images','AI nano':A+'ai/PicoTrex_Awesome-Nano-Banana-images'}
    for k,p in S.items():
        f=files(p);random.shuffle(f);L=[]
        for x in f:
            try:
                im=Image.open(x);im.load()
                if min(im.size)>=256:L.append(im.convert('RGB'))
            except Exception:pass
            if len(L)>=150:break
        s=run(L,1)[:,0];print(k,len(L),'sizes',L[0].size,L[-1].size,'said AI: %.1f%%'%(100*(s>.5).mean()),'median %.3f'%np.median(s),flush=True)
