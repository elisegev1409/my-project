# turns the rendered places into app files: the picture, how light falls there, reflections, and the colored lights
import os,json,sys,math
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np
from PIL import Image
D='/home/claude/work/v5/places/';O='/home/claude/work/v5/app/places/';os.makedirs(O,exist_ok=True)
rd=lambda f:cv2.imread(f,cv2.IMREAD_UNCHANGED)[...,:3][...,::-1].astype(np.float32)
def exr(f):
    try:
        a=rd(f)
        if a is not None:return a
    except Exception:pass
    import bpy
    im=bpy.data.images.load(f);w,h=im.size;return np.array(im.pixels[:],np.float32).reshape(h,w,-1)[::-1,:,:3]
P={}
if os.path.exists(O+'../places.json'):P=json.load(open(O+'../places.json'))
for n in sys.argv[1:]:
    o=json.load(open(f'{D}{n}.json'));e=exr(f'{D}{n}_env.exr');h,w=e.shape[:2];e=np.minimum(e,60)
    v,u=np.mgrid[0:h,0:w];th=((u+.5)/w-.5)*2*np.pi;ph=(.5-(v+.5)/h)*np.pi;x=np.sin(th)*np.cos(ph);y=np.sin(ph);z=-np.cos(th)*np.cos(ph);dw=(2*np.pi/w)*(np.pi/h)*np.cos(ph)
    Y=[np.full_like(x,.282095),.488603*y,.488603*z,.488603*x,1.092548*x*y,1.092548*y*z,.315392*(3*z*z-1),1.092548*x*z,.546274*(x*x-y*y)];A=[1,2/3,2/3,2/3,.25,.25,.25,.25,.25];K=[.282095,.488603,.488603,.488603,1.092548,1.092548,.315392,1.092548,.546274]
    sh=[]
    for i in range(9):sh+=[float((e[...,c]*Y[i]*dw).sum()*A[i]*K[i]) for c in range(3)]
    if o['sund'] and not o['keyd']:d=o['sund'];kd=[d[0],d[2],-d[1]];kc=[c/math.pi for c in o['sunc']]
    else:d=o['keyd'];kd=[d[0],d[2],-d[1]];kc=o['keyc']
    kd=[round(q,4) for q in kd];kc=[round(q,4) for q in kc]
    en=cv2.GaussianBlur(np.dstack([e,e,e])[...,:3],(0,0),.6);Image.fromarray((np.sqrt(np.clip(en/8,0,1))*255).astype(np.uint8)).save(f'{O}{n}_e.webp',quality=88,method=6)
    if os.path.exists(f'{D}{n}_led.exr'):
        l=exr(f'{D}{n}_led.exr');g=np.dstack([l[...,0],l[...,1],l[...,0]*0]);k=np.percentile(g,99.6)+1e-6;g=np.sqrt(np.clip(g/k,0,1));H=g.shape[0];Image.fromarray((g*255).astype(np.uint8)).resize((int(400*g.shape[1]/H),400),Image.LANCZOS).save(f'{O}{n}_g.webp',quality=86,method=6)
    fs=sorted([f for f in os.listdir(D) if f.startswith(n+'_') and f.endswith('.png') and 'duvet' not in f],key=lambda f:os.path.getsize(D+f));im=Image.open(D+fs[-1]).convert('RGB');im.save(f'{O}{n}.webp',quality=84,method=6)
    # its own colors, for skies and panels around it
    s=np.asarray(im.resize((8,8),Image.BOX)).astype(int);hx=lambda q:'#%02x%02x%02x'%tuple(int(t) for t in q)
    P[n]=dict(sh=[round(q,4) for q in sh],key=dict(d=kd,c=kc),exp=round(2**o['exp'],3),rf=o['rf'],rl=o['rl'],top=hx(s[0].mean(0)),mid=hx(s[3:5].reshape(-1,3).mean(0)),low=hx(s[-1].mean(0)),w=im.size[0],h=im.size[1])
    print(n,im.size,os.path.getsize(f'{O}{n}.webp')//1024,'KB key',kd,kc,'amb',[round(q,2) for q in sh[:3]])
json.dump(P,open(O+'../places.json','w'));open(O+'../places.js','w').write('// how light falls in every place\nconst PLACE='+json.dumps(P,separators=(',',':'))+';\n')
