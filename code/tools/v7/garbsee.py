# looks at the modelled clothes: garbsee.py out.png dir name...
import sys,numpy as np
from PIL import Image
O=[]
for n in sys.argv[3:]:
    d=np.load(f'{sys.argv[2]}/{n}.npz');s=d['s'];u=d['u'];a=s[...,3:];c=np.clip(s[...,:3]/np.maximum(a,1e-4),0,2);id=u[...,2:3];col=np.where(id<.5,[[.75,.16,.22]],np.where(id<1.5,[[.95,.80,.45]],[[.80,.78,.74]]));ch=((np.floor(u[...,0:1]/.05)+np.floor(u[...,1:2]/.05))%2)*.25+.85;o=c*1.35*col*ch;o=np.clip(o,0,1)**(1/2.2)*a+(1-a);O.append(o)
w=max(1,min(6,len(O)));h=(len(O)+w-1)//w;H,W=O[0].shape[:2];im=np.ones((H*h,W*w,3))
for i,o in enumerate(O):im[(i//w)*H:(i//w+1)*H,(i%w)*W:(i%w+1)*W]=o
Image.fromarray((im*255).astype('uint8')).save(sys.argv[1])
