import sys;sys.path.insert(0,'/home/claude/work/v9/tools')
from sheet8 import *
import glob
allf=sorted(os.path.basename(f)[:-4] for f in glob.glob('/home/claude/work/v9/mv/*.npz'))
def grid(names,out,n=8,w=88,h=122,cols=2):
    rows=(len(names)+cols-1)//cols;im=Image.new('RGB',(cols*(n*w+10),rows*(h+14)),(0,0,0));dr=ImageDraw.Draw(im)
    for i,nm in enumerate(names):
        G,X,d=world(f'/home/claude/work/v9/mv/{nm}.npz');T=len(X['Pelvis']);x0=(i%cols)*(n*w+10);y0=(i//cols)*(h+14)
        for c in range(n):
            t=min(T-1,int((c+.5)*T/n));im.paste(draw(X,t,w,h,.25,G),(x0+c*w,y0+14))
        dr.text((x0+4,y0+1),f'{nm}   {d:.1f}s',fill=(255,255,120))
    im.save(out,quality=86)
pre=sys.argv[1];out=sys.argv[2];names=[x for x in allf if __import__('re').search(pre,x)]
k=int(sys.argv[3]) if len(sys.argv)>3 else 0;names=names[k*16:(k+1)*16];print(len(names),names);grid(names,out)
