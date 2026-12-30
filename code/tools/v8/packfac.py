import cv2,numpy as np
from PIL import Image
O='/home/claude/work/v6/tmp/fac/';A='/home/claude/work/v6/app/places/'
def sr(x):x=np.clip(x,0,1);return np.where(x<=.0031308,12.92*x,1.055*np.maximum(x,1e-6)**(1/2.4)-.055)
def load(i,m):return cv2.imread(f'{O}{i:02d}{m}.png',-1).astype(np.float32)[...,::-1]/65535
C,N,G=[],[],[]
for i in range(16):
    c,n,a,g=[load(i,m) for m in 'cnag'];C.append(sr(c));N.append(np.dstack([n[...,0],n[...,1],a[...,0]]));G.append(g)
def sheet(L,f,q):
    r=np.vstack([np.hstack(L[k*4:k*4+4]) for k in range(4)]);im=Image.fromarray((np.clip(r,0,1)*255+.5).astype(np.uint8));im.save(A+f,quality=q,method=6);import os;print(f,im.size,os.path.getsize(A+f)//1024,'KB')
sheet(C,'fac_c.webp',84);sheet(N,'fac_n.webp',86);sheet(G,'fac_g.webp',88)
