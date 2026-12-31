import sys;sys.path.insert(0,'.')
import shoe,numpy as np,cv2
g,k=sys.argv[1],sys.argv[2];s,o=shoe.kind(k,g);F=s.F;print('grid',F['n'],'last min',s.last.min(),'raw',F['D'].min(),F['D'].max())
def pic(a):
    a=np.asarray(a);im=np.zeros(a.shape+(3,),np.uint8);im[...,1]=np.clip(128-a*8000,0,255);im[...,2]=np.clip(128+a*8000,0,255);im[abs(a)<.0007]=255;return im
D=np.minimum.reduce([p[0] for p in s.parts]);mw=int((shoe.F_w(s)-F['lo'][2])/shoe.H);a=pic(F['D'][:,:,mw].T[::-1]);b=pic(s.last[:,:,mw].T[::-1]);c=pic(D[:,:,mw].T[::-1]);d=pic(s.fp[:,0,:].T);e=pic(D[:,int(.045/shoe.H),:].T);cv2.imwrite('/home/claude/work/v9/s/sl.png',cv2.resize(np.vstack([np.hstack([a,b,c]),np.hstack([np.pad(q,((0,a.shape[0]-q.shape[0]),(0,0),(0,0))) for q in(d,e,pic(F['D'][:,int(.045/shoe.H),:].T))])]),None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST))
