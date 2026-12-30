import sys,pickle;sys.path.insert(0,'/home/claude/work/v8/tools')
import cmu
from sheet8 import *
import sheet8,life8
def go(g,names,out,per=12,w=112,h=158,yaw=.0):
    life8.use(g);sheet8.B=cmu.B;R=pickle.load(open(f'/home/claude/work/v8/mv/poses_{g}.pkl','rb'));names=names or list(R)
    im=Image.new('RGB',(per*w,len(names)*(h+14)),(0,0,0));dr=ImageDraw.Draw(im)
    for r,n in enumerate(names):
        c=R[n];G,X=cmu.fk(c['q'],c['p'],cmu.B);N=len(c['q'])
        for k in range(per):
            t=int(k*N/per);im.paste(draw(X,t,w,h,yaw,G),(k*w,r*(h+14)+14));dr.text((k*w+3,r*(h+14)+15),f'{t/15:.1f}',fill=(255,255,120))
        dr.text((3,r*(h+14)+1),f'{g} {n} {N/15:.1f}s',fill=(255,255,255))
    im.save(out,quality=88)
go(sys.argv[1],[x for x in sys.argv[2].split(',') if x],sys.argv[3],int(sys.argv[4]) if len(sys.argv)>4 else 12,yaw=float(sys.argv[5]) if len(sys.argv)>5 else 0.)
