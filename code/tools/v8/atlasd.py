from PIL import Image
import numpy as np,os
im=Image.new('RGBA',(2048,1008),(0,0,0,0))
def clean(a):
    x=np.asarray(a).astype(float);r,g,b=[x[...,i] for i in range(3)];m=np.maximum(r,b);x[...,1]=np.minimum(g,m*1.12+6);return Image.fromarray(x.clip(0,255).astype('uint8'),'RGBA')
for r,i in enumerate([4,1,8,12,15,14]):
    for k in range(16):
        a=clean(Image.open(f'crowd/dance{i}_{k}.png').convert('RGBA')).resize((128,168),Image.LANCZOS);im.paste(a,(k*128,r*168))
im.save('app/pics/party.webp',quality=76,alpha_quality=80,method=6);print(os.path.getsize('app/pics/party.webp')//1024,'KB')
b=Image.new('RGB',im.size,(60,50,90));b.paste(im,(0,0),im);b.save('s/party.png')
