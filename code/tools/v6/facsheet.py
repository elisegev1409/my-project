import cv2,numpy as np,sys
O='/home/claude/work/v6/tmp/fac/'
def sr(x):x=np.clip(x,0,1);return np.where(x<=.0031308,12.92*x,1.055*np.maximum(x,1e-6)**(1/2.4)-.055)
def load(i,m):
    a=cv2.imread(f'{O}{i:02d}{m}.png',-1).astype(np.float32)/65535;return a
S=[]
for i in range(16):
    c,n,a,g=[load(i,m) for m in 'cnag'];N=n[...,::-1]*2-1;L=np.array([.45,.55,.7]);L/=np.linalg.norm(L);d=np.clip((N*L).sum(-1),0,1)[...,None];gl=g[...,2:3];k=c*(d*1.1+.55)*(a**1.2);k=k*(1-gl*.35)+gl*np.array([.32,.24,.18])*.35;S.append((sr(k)*255).astype(np.uint8))
rows=[np.hstack(S[r*4:r*4+4]) for r in range(4)];cv2.imwrite('/home/claude/work/v6/s/fac.png',cv2.resize(np.vstack(rows),(1400,1400),interpolation=cv2.INTER_AREA))
