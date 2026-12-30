from PIL import Image
import glob,re,numpy as np,os
W=2048;im=Image.new('RGBA',(W,1168),(0,0,0,0));ids=sorted(int(re.findall(r'sit(\d+)',f)[0]) for f in glob.glob('crowd/sit*.png'))
def clean(a):
    x=np.asarray(a).astype(float);r,g,b,al=[x[...,i] for i in range(4)];m=np.maximum(r,b);x[...,1]=np.minimum(g,m*1.12+6);return Image.fromarray(x.clip(0,255).astype('uint8'),'RGBA')
for k,i in enumerate(ids):
    a=clean(Image.open(f'crowd/sit{i}.png').convert('RGBA')).crop((126,0,512,528)).resize((146,200),Image.LANCZOS);im.paste(a,((k%14)*146,(k//14)*200))
for k,(i,d) in enumerate([(4,'f'),(6,'f'),(20,'f'),(15,'f'),(4,'b'),(6,'b'),(20,'b'),(15,'b')]):
    for t in range(8):
        a=clean(Image.open(f'crowd/walk{i}{d}_{t}.png').convert('RGBA')).resize((96,192),Image.LANCZOS);n=k*8+t;im.paste(a,((n%21)*96,400+(n//21)*192))
im.save('app/pics/crowd.webp',quality=80,alpha_quality=85,method=6);print(os.path.getsize('app/pics/crowd.webp')//1024,'KB')
