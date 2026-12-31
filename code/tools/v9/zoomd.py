import sys,pickle;sys.path.insert(0,'/home/claude/work/v9/tools')
import cmu
from sheet8 import *
import sheet8,life8
g,names,out=sys.argv[1],sys.argv[2],sys.argv[3];per=int(sys.argv[4]);w,h=96,136
life8.use(g);sheet8.B=cmu.B
R=pickle.load(open(f'/home/claude/work/v9/mv/dance_{g}.pkl','rb')) if names!='rec' else pickle.load(open('/home/claude/work/v9/mv/dance_rec.pkl','rb'))[0 if g=='f' else 1]
names=list(R) if names in('rec','all') else names.split(',')
im=Image.new('RGB',(per*w,len(names)*(h+14)),(0,0,0));dr=ImageDraw.Draw(im)
for r,n in enumerate(names):
    c=R[n];G,X=cmu.fk(c['q'],c['p'],cmu.B);N=len(c['q']);bp=c.get('bpm',0)
    for k in range(per):
        t=int((k+1)*30*60/bp)-3 if bp else int(k*N/per)
        t%=N;im.paste(draw(X,t,w,h,.2,G),(k*w,r*(h+14)+14));dr.text((k*w+3,r*(h+14)+15),f'{t/30:.1f}',fill=(255,255,120))
    dr.text((3,r*(h+14)+1),f'{g} {n} {N/30:.1f}s',fill=(255,255,255))
im.save(out,quality=88)
