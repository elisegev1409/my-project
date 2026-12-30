import sys;sys.path.insert(0,'/home/claude/work/v8/tools')
from sheet8 import *
# python zoom8.py out.jpg "name:from:to:step" ... : front (and a quarter turn) of the same moments
def main(out,specs,w=104,h=146,per=14):
    rows=[]
    for s in specs:
        n,a,b,st=s.split(':');a,b,st=float(a),float(b),float(st);G,X,d=world(f'/home/claude/work/v8/mv/{n}.npz');ts=np.arange(a,b+1e-6,st)
        for k in range(0,len(ts),per):rows.append((n,G,X,ts[k:k+per]))
    im=Image.new('RGB',(per*w,len(rows)*(h+14)),(0,0,0));dr=ImageDraw.Draw(im)
    for r,(n,G,X,ts) in enumerate(rows):
        for c,t in enumerate(ts):
            k=min(len(X['Pelvis'])-1,int(round(t*15)));im.paste(draw(X,k,w,h,.2,G),(c*w,r*(h+14)+14));dr.text((c*w+3,r*(h+14)+15),f'{t:.1f}',fill=(255,255,120))
        dr.text((3,r*(h+14)+1),n,fill=(255,255,255))
    im.save(out,quality=88)
main(sys.argv[1],sys.argv[2:])
