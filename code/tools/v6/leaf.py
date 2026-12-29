# leaves for the trees: two round clusters, a palm frond, a flower bush. drawn 4x bigger and made smaller
import math,random
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
random.seed(4);S=1024;K=[]
def leaf(d,x,y,a,l,w,c):
    P=[];n=9
    for i in range(n+1):t=i/n;P.append((t*l,math.sin(t*math.pi)**.8*w))
    for i in range(n,-1,-1):t=i/n;P.append((t*l,-math.sin(t*math.pi)**.8*w))
    ca,sa=math.cos(a),math.sin(a);Q=[(x+p*ca-q*sa,y+p*sa+q*ca) for p,q in P];d.polygon(Q,fill=c);h=[(x+p*ca-q*sa,y+p*sa+q*ca) for p,q in P[:n+1]]+[(x+l*ca,y+l*sa),(x,y)];d.polygon(h,fill=tuple(min(255,int(v*1.13)) for v in c[:3])+(255,));d.line([(x,y),(x+l*ca,y+l*sa)],fill=tuple(int(v*.78) for v in c[:3])+(255,),width=3)
def cluster(cols,n,l,w,seed,fl=None):
    random.seed(seed);im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im)
    for i in range(12):a=random.random()*6.283;r=S*.36*random.random()**.5;d.line([(S/2,S/2),(S/2+math.cos(a)*r*1.1,S/2+math.sin(a)*r*1.1)],fill=(74,58,42,255),width=9)
    for i in range(n):
        t=i/n;r=S*.40*random.random()**.55*(1.05-.25*t);a=random.random()*6.283;x,y=S/2+math.cos(a)*r,S/2+math.sin(a)*r;b=.55+.55*t+random.uniform(-.08,.08)+(.12 if y<S/2 else -.06);c=random.choice(cols);c=tuple(max(0,min(255,int(v*b))) for v in c)+(255,);leaf(d,x,y,a+random.uniform(-1.1,1.1),l*random.uniform(.75,1.15),w*random.uniform(.8,1.1),c)
        if fl and random.random()<.22:
            for q in range(5):e=q*1.2566+i;d.ellipse([x+math.cos(e)*17-17,y+math.sin(e)*17-17,x+math.cos(e)*17+17,y+math.sin(e)*17+17],fill=tuple(int(v*(.8+.25*t)) for v in fl)+(255,))
    return im
def frond():
    im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im);n=62
    for i in range(n):
        t=i/(n-1);x=30+t*(S-90);y=S/2;l=(250*math.sin(min(1,t*1.5+.12)*math.pi*.5)*(1-t**3*.78)+30)
        for s in(-1,1):b=random.uniform(.78,1.12);leaf(d,x,y,s*(1.02-.42*t)+random.uniform(-.06,.06),l*random.uniform(.9,1.05),11,tuple(int(v*b) for v in random.choice([(96,140,62),(112,152,68),(84,126,58)]))+(255,))
    d.line([(8,S/2),(S-40,S/2)],fill=(150,142,86,255),width=13);return im
A=[cluster([(86,128,52),(70,112,46),(104,146,62),(60,98,44)],330,96,25,1),cluster([(112,150,72),(94,134,64),(134,168,86),(78,116,58)],420,74,15,2),frond(),cluster([(84,126,56),(70,110,50),(98,140,66)],300,78,24,3,(226,70,140))]
o=Image.new('RGBA',(1024,1024),(0,0,0,0))
for i,a in enumerate(A):
    a=a.resize((512,512),Image.LANCZOS);p=np.array(a).astype(np.float32);m=p[...,3:]/255
    # spread the color under the transparent part, so the edges stay green
    c=p[...,:3];w=m.copy();acc=c*w;wt=w.copy()
    from scipy.ndimage import gaussian_filter
    for s in(3,9,30):g=gaussian_filter(acc,(s,s,0));h=gaussian_filter(wt,(s,s,0));f=g/np.maximum(h,1e-4);c=np.where(wt>.4,acc/np.maximum(wt,1e-4),f);acc=np.where(wt>.4,acc,f*.41);wt=np.maximum(wt,.41*(h>1e-3))
    p[...,:3]=np.where(m>.5,p[...,:3],c);o.paste(Image.fromarray(np.clip(p,0,255).astype(np.uint8),'RGBA'),((i%2)*512,(i//2)*512))
# color and shape next to each other, without transparency, so nothing gets lost on the way
r=np.array(o);im=Image.fromarray(np.hstack([r[...,:3],np.repeat(r[...,3:],3,2)]));im.save('/home/claude/work/v6/app/places/leaf.webp',quality=82,method=6);bg=Image.new('RGB',(1024,1024),(200,215,230));bg.paste(o,(0,0),o);bg.save('/home/claude/work/v6/s/leaf.png')
import os;print(im.size,os.path.getsize('/home/claude/work/v6/app/places/leaf.webp')//1024,'KB')
