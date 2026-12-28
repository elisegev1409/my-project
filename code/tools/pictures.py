# turns the finished pictures into the app's image files
from PIL import Image
import numpy as np, os, shutil
O='app/img';os.makedirs(O,exist_ok=True);OLD='/home/claude/my-project/code/app/img/'
def go(src,out,face=None):
    if not os.path.exists(src):print('missing',src);return
    im=Image.open(src).convert('RGBA');im.save(f'{O}/{out}.webp',quality=86,method=6,alpha_quality=80)
    if face:
        a=np.asarray(im)[...,3];ys=np.where((a>=250).sum(1)>14)[0];t=ys[0];row=a[t+40:t+80];xs=np.where(row>=250)[1];x=int(np.median(xs))+{'6':24,'0':10}.get(out,0);s=164;c=im.crop((x-s//2,t-14,x+s//2,t-14+s)).resize((112,112),Image.LANCZOS);b=Image.new('RGB',(112,112),(11,9,17));b.paste(c,(0,0),c);b.save(f'{O}/{face}.webp',quality=86,method=6)
for i in range(12):go(f'look_full/cast{i}.png',str(i),f'f{i}')
go('look_full/cast12.png','me','fme')
for i in(1,2,3,4,7,10):go(f'look_full/theme{i}.png',f't{i}')
for k in 'walk glitch portal swarm meteor aurora orbit crown'.split():Image.open(f'th/{k}.png').convert('RGB').save(f'{O}/e_{k}.webp',quality=82,method=6)
for a,b in(('face.webp','face.webp'),('9.webp','wear.webp')):
    if not os.path.exists(f'{O}/{b}'):shutil.copy(OLD+a,f'{O}/{b}')
print(sum(os.path.getsize(f'{O}/{f}') for f in os.listdir(O))//1024,'KB')
