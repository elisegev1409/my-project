# a real catwalk: hips and legs of the one recording, arms that swing freely of another one, step on step
import life8;life8.FPS=30
from life8 import *
import cmu,json,struct
def w30(n):
    d=np.load('/home/claude/work/v9/mv30/'+n+'.npz',allow_pickle=True);N=[str(x) for x in d['n']];i=[N.index(x) for x in MN];q=d['q'][:,i].astype(float);q/=np.linalg.norm(q,axis=-1,keepdims=True);k=cmu.B['hip']/float(d['hip']);return dict(q=cont(q),p=d['p'].astype(float)*k,d=float(d['d']))
def phase(c):
    # where in the step the left foot is most in front
    G,X=fk(c['q'],c['p'],cmu.B);return int(np.argmax(X['L Foot'][:,2]-X['R Foot'][:,2]))
def roll(c,n,s):
    q=c['q'][:-1];p=c['p'][:-1];N=len(q);i=(np.arange(n+1)/n*N+s)%N;a=np.floor(i).astype(int)%N;b=(a+1)%N;f=(i-np.floor(i))[:,None];return dict(q=cont(slerp(q[a],q[b],f*np.ones((1,len(MN))))),p=p[a]*(1-f)+p[b]*f)
use('f');leg=w30('f_walk_extremefemale');arm=w30('f_walk_self-assured');n=34;A=roll(leg,n,phase(leg));B2=roll(arm,n,phase(arm))
C=take(A,B2,ARM('L')+ARM('R'),1.);C=take(C,B2,['Spine2'],.35)
# the shoulders stay back and the chin is level
for x,a in(('Spine1',-.04),('Neck',-.02)):bendw(C,x,(1,0,0),np.ones(len(C['q']))*a)
C['p'][:,0]-=C['p'][:,0].mean();d=n/30*1.02;v=1.72*(1.0/d)*cmu.B['hip']/.9194
G,X=fk(C['q'],C['p'],cmu.B);print('strut',len(C['q']),'dur',round(d,2),'speed',round(v,2),'foot x',np.round([X['L Foot'][:,0].min(),X['R Foot'][:,0].max()],3))
def repack(nm,new):
    h,u,o=unpack(nm);names,hip,M=moves(nm);assert names==MN;H={'c':{},'q':8191,'n':MN,'hip':hip};A_=[];off=0
    for k,r in h['c'].items():
        c=M[k]
        if k in new:q,p,dd,sp=new[k];p=p*hip/cmu.B['hip']
        else:q,p,dd,sp=c['q'],c['p'],r[2],r[3]
        w=np.where(q[...,3:]<0,-1.,1.);A_.append((np.round(q[...,:3]*w*8191).clip(-8191,8191).astype(np.int16),np.round(p*1e4).astype(np.int16)));H['c'][k]=[off,len(q),round(dd,4),round(sp,3)]+list(r[4:]);off+=len(q)
    raw=[]
    for q,p in A_:
        for x in(q.reshape(len(q),-1),p):
            dl=np.diff(x.astype(np.int32),axis=0,prepend=0).astype(np.int16).T.astype('<i2').tobytes();b=np.frombuffer(dl,np.uint8);raw.append(np.concatenate([b[0::2],b[1::2]]).tobytes())
    j=json.dumps(H,separators=(',',':')).encode();j+=b' '*(-len(j)%4);z=zlib.compressobj(9,zlib.DEFLATED,-15);s=base64.b64encode(z.compress(np.uint32(len(j)).tobytes()+j+b''.join(raw))+z.flush()).decode();open(APP+nm+'.js','w').write(f"PACK['{nm}']='{s}'");print('PACKED',nm,{k:v[1:4] for k,v in H['c'].items()},len(s)//1024,'KB')
repack('f',{'strut':(C['q'],C['p'],d,v)})
