# reads the open recordings of Carnegie Mellon (free to use, http://mocap.cs.cmu.edu) and gives world rotations and positions of every joint
import numpy as np,re,os
D='/home/claude/assets/cmu/';U=.0564444
def rx(a):c,s=np.cos(a),np.sin(a);o=np.zeros_like(a);i=np.ones_like(a);return np.stack([i,o,o,o,c,-s,o,s,c],-1).reshape(a.shape+(3,3))
def ry(a):c,s=np.cos(a),np.sin(a);o=np.zeros_like(a);i=np.ones_like(a);return np.stack([c,o,s,o,i,o,-s,o,c],-1).reshape(a.shape+(3,3))
def rz(a):c,s=np.cos(a),np.sin(a);o=np.zeros_like(a);i=np.ones_like(a);return np.stack([c,-s,o,s,c,o,o,o,i],-1).reshape(a.shape+(3,3))
RF={'X':rx,'Y':ry,'Z':rz}
_c={}
def read(name,fps=30):
    if (name,fps) in _c:return _c[(name,fps)]
    t=open(D+name+'.bvh').read().split('\n');J=[];st=[];i=0;ch=[]
    while not t[i].startswith('MOTION'):
        l=t[i].split()
        if l:
            if l[0] in('ROOT','JOINT'):J.append(dict(n=l[1],p=st[-1] if st else -1,o=None,c=[]));st.append(len(J)-1)
            elif l[0]=='End':st.append(-2);J.append(dict(n=J[[s for s in st if s>=0][-1]]['n']+'_end',p=[s for s in st if s>=0][-1],o=None,c=[]));st[-1]=len(J)-1
            elif l[0]=='OFFSET':J[st[-1]]['o']=np.array(list(map(float,l[1:4])))
            elif l[0]=='CHANNELS':J[st[-1]]['c']=l[2:]
            elif l[0]=='}':st.pop()
        i+=1
    nf=int(t[i+1].split()[1]);dt=float(t[i+2].split()[-1]);M=np.array([list(map(float,x.split())) for x in t[i+3:i+3+nf]])
    # the first picture is the T-pose, after it the recording
    idx=np.arange(1,nf,(1/fps)/dt);f0=np.floor(idx).astype(int);f0=np.minimum(f0,nf-1);X=np.concatenate([M[:1],M[f0]])
    o=0;G=[];P=[]
    for j in J:
        R=np.broadcast_to(np.eye(3),(len(X),3,3)).copy();off=np.broadcast_to(j['o'],(len(X),3)).copy()
        for c in j['c']:
            v=X[:,o];o+=1
            if c.endswith('position'):off[:,'XYZ'.index(c[0])]=v+(j['o']['XYZ'.index(c[0])] if j['p']>=0 else 0)
            else:R=R@RF[c[0]](np.radians(v))
        if j['p']<0:P.append(off);G.append(R)
        else:P.append(P[j['p']]+np.einsum('tij,tj->ti',G[j['p']],off));G.append(G[j['p']]@R)
    r=dict(n=[j['n'] for j in J],p=[j['p'] for j in J],G=np.stack(G,1),P=np.stack(P,1)*U,fps=fps);_c[(name,fps)]=r;return r
def sheet(names,out,k=10,w=150,h=190,scale=70,t0=0,t1=None,view=0):
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(w*k+70,h*len(names)),'white');d=ImageDraw.Draw(im)
    for r,nm in enumerate(names):
        nm,a,b=(nm.split(':')+[None,None])[:3];pr=nm.split('+');A=[read(x) for x in pr];T=len(A[0]['P'])-1;a=int(float(a)*30) if a else 0;b=int(float(b)*30) if b else T
        fr=np.linspace(max(1,a+1),max(2,min(T,b)),k).astype(int);d.text((4,r*h+6),nm,fill='black');d.text((4,r*h+20),f'{a/30:.1f}-{b/30:.1f}s',fill='gray')
        for c,f in enumerate(fr):
            cen=np.mean([x['P'][f,0] for x in A],0)
            for q,x in enumerate(A):
                p=x['P'][f];X=(p[:,0]-cen[0])*np.cos(view)+(p[:,2]-cen[2])*np.sin(view);sx=70+c*w+w/2+X*scale;sy=(r+1)*h-14-p[:,1]*scale
                for j,pp in enumerate(x['p']):
                    if pp>=0:
                        nn=x['n'][j];d.line([sx[pp],sy[pp],sx[j],sy[j]],fill=('#d02040' if 'Right' in nn or nn.startswith('R') else '#2050d0') if q==0 else ('#d08020' if 'Right' in nn or nn.startswith('R') else '#109060'),width=2)
            d.line([70+c*w,(r+1)*h-14,70+(c+1)*w,(r+1)*h-14],fill='#ccc');d.text((74+c*w,r*h+4),f'{f/30:.1f}',fill='#888')
    im.save(out)
if __name__=='__main__':
    import sys;sheet(sys.argv[2:],sys.argv[1],k=int(os.environ.get('K','12')),view=float(os.environ.get('V','0')))
