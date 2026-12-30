# packs the modelled clothes: light + which fabric (one grey picture, half and half) and where on the cloth each point is (lossless)
import sys,json,base64,io,numpy as np
from PIL import Image
src,out=sys.argv[1:3];O={}
for n in 'robe gown kurta poncho wrap scarf belt turban beads sandals bag fabric'.split():
    d=np.load(f'{src}/{n}.npz');s=d['s'];u=d['u'];a=np.clip(s[...,3],0,1);c=s[...,:3].mean(2)/np.maximum(a,1e-3);ys,xs=np.nonzero(a>.02);y0,y1,x0,x1=max(0,ys.min()-3),min(a.shape[0],ys.max()+4),max(0,xs.min()-3),min(a.shape[1],xs.max()+4);y1-=(y1-y0)%2;x1-=(x1-x0)%2
    a,c,u=a[y0:y1,x0:x1],c[y0:y1,x0:x1],u[y0:y1,x0:x1];med=np.median(c[a>.95]);sh=np.clip(c/med,0,2.6);sh[a<.02]=1
    # spread the edge colours outwards, so nothing dark bleeds in
    m=a>.5;U,V,I=[np.where(m,u[...,k],0) for k in range(3)];
    from scipy import ndimage as nd
    ix=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);U,V,I=U[tuple(ix)],V[tuple(ix)],I[tuple(ix)];e=np.where(a>.6,sh,sh[tuple(ix)]);h,w=a.shape
    g=np.concatenate([np.sqrt(e/2.6)*255,np.round(I)*120,a*255],1).round().astype('uint8');b=io.BytesIO();Image.fromarray(g).convert('RGB').save(b,'WEBP',quality=84,method=6)
    Uh,Vh=U[::2,::2],V[::2,::2];yy,xx=np.mgrid[0:Uh.shape[0],0:Uh.shape[1]];M=np.stack([xx.ravel(),yy.ravel(),np.ones(xx.size)],1);w8=m[::2,::2].ravel();P=[];R=[]
    for q in(Uh,Vh):
        k,*_=np.linalg.lstsq(M[w8],q.ravel()[w8],rcond=None);r=q-(M@k).reshape(q.shape);lo,hi=r[m[::2,::2]].min(),r[m[::2,::2]].max();r=np.clip((r-lo)/max(hi-lo,1e-6),0,1);P.append([round(float(v),7) for v in(*k,lo,hi-lo)]);R.append((r*255).round().astype('uint8'))
    z=np.stack([R[0],R[1],np.zeros_like(R[0])],2);b2=io.BytesIO();Image.fromarray(z).save(b2,'WEBP',lossless=True,quality=100,method=6)
    O[n]={'w':w,'h':h,'s':base64.b64encode(b.getvalue()).decode(),'u':base64.b64encode(b2.getvalue()).decode(),'p':P};print(n,w,h,len(b.getvalue()),len(b2.getvalue()))
open(out,'w').write('window.GARBP='+json.dumps(O,separators=(',',':'))+';\n');print(sum(len(v['s'])+len(v['u']) for v in O.values())//1024,'KB')
