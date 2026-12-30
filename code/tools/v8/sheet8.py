# stick-figure sheets of recorded movements, to choose from. columns are moments in time
import sys;sys.path.insert(0,'/home/claude/work/v8/tools')
import numpy as np,glob,os
from PIL import Image,ImageDraw,ImageFont
from cmu import B,q2m
def world(f):
    d=np.load(f,allow_pickle=True);N=[str(x).replace('Bip01 ','') for x in d['n']];Q=d['q'].astype(float);P=d['p'].astype(float);k=0.93/float(d['hip']);G={};X={}
    for x in N:
        if x not in B['ix']:continue
        i=B['ix'][x];p=B['par'][i];L=q2m(Q[:,N.index(x)])
        if p<0:G[x]=L;X[x]=P*k
        else:
            pn=B['n'][p]
            if pn not in G:continue
            G[x]=G[pn]@L;X[x]=X[pn]+np.einsum('tij,j->ti',G[pn],B['off'][i])
    return G,X,float(d['d'])
def draw(X,t,w=150,h=210,yaw=0.0,G=None):
    im=Image.new('RGB',(w*2,h*2),(16,15,24));dr=ImageDraw.Draw(im);c,s=np.cos(yaw),np.sin(yaw);sc=h*2/1.98
    def pt(x):
        v=X[x][t];return(w+(v[0]*c+v[2]*s)*sc,h*2-12-v[1]*sc)
    def dep(x):v=X[x][t];return -v[0]*s+v[2]*c
    segs=[]
    for a,b,wd,col in[('Pelvis','Spine2',46,(70,70,100)),('Spine2','Neck',30,(80,80,110)),('Neck','Head',22,(190,150,130)),('L UpperArm','L Forearm',17,(255,150,70)),('L Forearm','L Hand',14,(255,175,95)),('R UpperArm','R Forearm',17,(70,170,255)),('R Forearm','R Hand',14,(100,195,255)),('L Thigh','L Calf',26,(190,90,40)),('L Calf','L Foot',20,(210,110,60)),('L Foot','L Toe0',14,(230,130,80)),('R Thigh','R Calf',26,(40,100,190)),('R Calf','R Foot',20,(60,120,210)),('R Foot','R Toe0',14,(80,140,230)),('L Clavicle','L UpperArm',24,(90,90,120)),('R Clavicle','R UpperArm',24,(90,90,120))]:
        if a in X and b in X:segs.append(((dep(a)+dep(b))/2,a,b,wd,col))
    for sd,col in(('L',(255,220,170)),('R',(180,230,255))):
        for f in range(5):
            ch=[f'{sd} Hand']+[f'{sd} Finger{f}{q}' for q in('','1','2')]
            for a,b in zip(ch,ch[1:]):
                if a in X and b in X:segs.append(((dep(a)+dep(b))/2+.02,a,b,5,col))
    for z,a,b,wd,col in sorted(segs,key=lambda q:q[0]):
        k=1+max(-.25,min(.25,z*.8));cc=tuple(int(max(0,min(255,v*k))) for v in col);A,B_=pt(a),pt(b);dr.line([A,B_],fill=cc,width=wd);r=wd/2;[dr.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=cc) for p in(A,B_)]
    if 'Head' in X:
        v=X['Head'][t]+(G['Head'][t]@np.array([.09,0.0,0]) if G is not None else np.array([0,.09,0]));x=w+(v[0]*c+v[2]*s)*sc;y=h*2-12-v[1]*sc;r=26;dr.ellipse([x-r*.8,y-r,x+r*.8,y+r],fill=(225,185,160))
    return im.resize((w,h),Image.LANCZOS)
def sheet(names,out,n=10,w=150,h=210,yaw=.0):
    im=Image.new('RGB',(n*w,len(names)*(h+16)),(0,0,0));dr=ImageDraw.Draw(im)
    for r,nm in enumerate(names):
        G,X,d=world(f'/home/claude/work/v8/mv/{nm}.npz');T=len(X['Pelvis'])
        for c in range(n):
            t=min(T-1,int((c+.5)*T/n));im.paste(draw(X,t,w,h,yaw,G),(c*w,r*(h+16)+16));dr.text((c*w+4,r*(h+16)+18),f'{t/15:.1f}',fill=(255,255,120))
        dr.text((4,r*(h+16)+2),f'{nm}   {d:.1f}s',fill=(255,255,255))
    im.save(out,quality=88)
if __name__=='__main__':
    sheet(sys.argv[2].split(','),sys.argv[1],int(sys.argv[3]) if len(sys.argv)>3 else 10)
