# the big moves. real recordings (Carnegie Mellon), cut together, with a fist on the floor and feet that stay where they stand
import sys;sys.path.insert(0,'/home/claude/work/v8/tools')
from cmu import *
def unwrap_yaw(c):
    G,_=fk(c['q'],c['p']);f=np.einsum('tij,jk,k->ti',G['Pelvis'],B['G'][B['ix']['Pelvis']].T,np.array([0,0,1.]));return np.unwrap(np.arctan2(f[:,0],f[:,2]))
def spin(c,ang):
    # turn the whole person around themselves, one angle for every picture
    k=MN.index('Pelvis');R=rav((0,1,0),ang);q=m2q(R@q2m(c['q'][:,k]));s=np.sign((q*c['q'][:,k]).sum(-1,keepdims=True));s[s==0]=1;c['q'][:,k]=q*s;return c
def turn(c,ang,piv=(0,0,0)):
    R=rotY(ang);k=MN.index('Pelvis');c['q'][:,k]=m2q(R@q2m(c['q'][:,k]));c['p']=(c['p']-np.array(piv))@R.T+np.array(piv);return c
def shift(c,d):c['p']=c['p']+np.asarray(d,float);return c
def cont(c):
    for t in range(1,len(c['q'])):
        s=np.sign((c['q'][t]*c['q'][t-1]).sum(-1,keepdims=True));s[s==0]=1;c['q'][t]*=s
    return c
def drift(c,a,b,to=(0,0)):
    # the way the person travels is taken back while they are in the air
    n=len(c['p']);d=c['p'][-1,[0,2]]-np.array(to);w=ease(np.arange(n),a,b);c['p'][:,0]-=d[0]*w;c['p'][:,2]-=d[1]*w;return c
def ahead(q,p,n=12):
    return dict(q=np.repeat(q[None],n,0),p=np.repeat(p[None],n,0))
def finish(c,n=10):
    # the end melts into standing still
    i=dict(q=np.repeat(IDLE['q'],n,0),p=np.repeat(IDLE['p'],n,0));y=yawof(c['q'][-n]);i=turn(i,y);i['p']=i['p']+np.array([c['p'][-n,0]-i['p'][0,0],0,c['p'][-n,2]-i['p'][0,2]]);w=np.linspace(0,1,n+1)[1:];w=w*w*(3-2*w);c['q'][-n:]=slerp(c['q'][-n:],i['q'],w[:,None]*np.ones((1,52)));c['p'][-n:]=c['p'][-n:]*(1-w[:,None])+i['p']*w[:,None];return cont(c)
def hero():
    a=ret('83_65',.98,2.0);b=mirror(ret('82_03',12.0,15.2,at=13.6));f=lambda s:int(round((s-12.0)*30))
    # the jump gets higher and stays longer in the air
    y0=.93;n0=len(a['p']);top=int(np.argmax(a['p'][:,1]));up=next(t for t in range(n0) if a['p'][t,1]>y0+.03);a=cut(a,0,top+3);h=1.38
    for t in range(up,len(a['p'])):a['p'][t,1]=y0+(a['p'][t,1]-y0)*h
    a=warp(a,np.concatenate([np.arange(0,up),np.arange(up,len(a['p'])-1,.80)]));tk=up
    b1=cut(b,f(12.04),f(12.62));c=join(a,b1,7);land=len(c['p'])-(f(12.62)-f(12.04))+(f(12.36)-f(12.04))
    # kneeling, put so the front foot stays where it landed
    k=cut(b,f(13.52),f(15.0));G1,X1=fk(c['q'][-1:],c['p'][-1:]);G2,X2=fk(k['q'],k['p']);y=yawof(c['q'][-1])-yawof(k['q'][0]);k=turn(k,y);G2,X2=fk(k['q'],k['p']);k=shift(k,(X1['L Foot'][0]-X2['L Foot'][3])*np.array([1,0,1]))
    # slow in the deepest moment, then up
    ts=np.concatenate([np.linspace(0,3,8),np.linspace(3,5,26)[1:],np.arange(5,len(k['q'])-1,.92)]);k=warp(k,ts);kn=len(c['p'])-2
    n=5;w=np.linspace(0,1,n+2)[1:-1];w=1-(1-w)**2;q=slerp(c['q'][-n:],k['q'][:n],w[:,None]*np.ones((1,52)));p=c['p'][-n:]*(1-w[:,None])+k['p'][:n]*w[:,None];c=cont(dict(q=np.concatenate([c['q'][:-n],q,k['q'][n:]]),p=np.concatenate([c['p'][:-n],p,k['p'][n:]])))
    N=len(c['p']);T=np.arange(N);hit=land+4;up2=hit+34
    # one full turn in the air, and looking at us again at the landing
    yw=unwrap_yaw(c);goal=np.round(yw[land+2]/(2*np.pi)-(.35 if yw[land]<0 else -.35))*2*np.pi;spin(c,(goal-yw[land+2])*ease(T,tk-3,land+1))
    # after a turn in the air the rest of the path has to be turned too
    d=goal-yw[land+2];pv=c['p'][land+2].copy();R=rotY(d);c['p'][land+2:]=((c['p'][land+2:]-pv)@R.T)+pv
    e=ease(T,land,hit+2)*(1-ease(T,up2-4,up2+16))
    c['p'][:,1]-=.075*e
    # the upper body goes down over the fist, a little to the right
    right=np.array([-1.,0,0]);G,X=fk(c['q'],c['p'])
    for x,k_ in(('Spine',.30),('Spine1',.34),('Spine2',.22)):bendw(c,x,(1,0,0),k_*e)
    bendw(c,'Spine1',(0,0,1),.20*e);bendw(c,'Spine2',(0,1,0),.18*e)
    look=ease(T,hit+9,hit+20);bendw(c,'Neck',(1,0,0),(.10-.42*look)*e);bendw(c,'Head',(1,0,0),(.18-.60*look)*e)
    # the fist hits the floor
    G,X=fk(c['q'],c['p']);s0=X['R UpperArm'][hit+6];fp=np.array([s0[0]-.03,.062,s0[2]+.10]);tg=np.repeat(fp[None],N,0);w1=ease(T,land-3,hit)*(1-ease(T,up2-2,up2+9));up_=(1-ease(T,land-6,hit))*.55;tg[:,1]+=up_;tg[:,2]-=up_*.35
    limb(c,'R',True,tg,(-1,.1,-.5),w1);aim(c,'R Hand',(.05,-1,.10),(.15,.1,-1),w1);fist(c,'R',ease(T,tk,land)*(1-ease(T,up2+10,up2+24)))
    # the other arm is a wing
    G,X=fk(c['q'],c['p']);sl=X['L UpperArm'];wg=sl+np.array([.36,.12,-.38]);limb(c,'L',True,wg,(.3,.2,-1),.92*e);aim(c,'L Hand',(.62,.25,-.62),(0,-1,-.2),.8*e)
    G,X=fk(c['q'],c['p']);rf=np.median(X['R Foot'][hit+2:up2+6],0);rf[1]=.175;lock(c,'L',land+3,up2+10,4);lock(c,'R',hit+2,up2+6,4,at=rf)
    c['p'][:,[0,2]]-=c['p'][0,[0,2]];drift(c,tk,land);finish(c,14);c['ev']={'up':round(tk/30,3),'hit':round(hit/30,3),'rise':round(up2/30,3)};return c
def fly(c,a=None,b=None,hold=5,tail=12,face0=True,keep=False):
    # a jump: a short quiet moment first, the travelling is taken back in the air, and at the end you simply stand there
    c=warp(c,np.concatenate([np.linspace(0,1.2,hold+1)[:-1],np.arange(1.2,len(c['q'])-1.01,1)]));a=int(a*30)+hold;b=int(b*30)+hold
    c['p'][:,[0,2]]-=c['p'][0,[0,2]]
    if not keep:drift(c,a,b)
    y0=yawof(c['q'][-1]);n=len(c['q']);
    if face0:spin(c,-((y0+np.pi)%(2*np.pi)-np.pi)*ease(np.arange(n),a,b))
    if not keep:c['p'][:,[0,2]]-=np.outer(ease(np.arange(n),a,b),c['p'][-1,[0,2]])
    finish(c,tail);return c
def dance(c,hold=4,tail=14,still=False):
    # a dance on the spot: slow travelling is taken away, steps stay
    p=c['p'].copy();t=np.arange(len(p));s=gauss(p[:,[0,2]],22);c['p'][:,[0,2]]-=s*(1 if still else .82);c=warp(c,np.concatenate([np.linspace(0,1.2,hold+1)[:-1],np.arange(1.2,len(c['q'])-1.01,1)]));y=gauss(unwrap_yaw(c)[:,None],45)[:,0];spin(c,-y*.75);finish(c,tail);return c
def add(c,**k):c['ev']={a:round(b,3) for a,b in k.items()};return c
def clips():
    C={}
    C['hero']=hero()
    C['flip']=add(fly(ret('88_01',0,1.68),.40,.74),up=.55,hit=.93)
    C['side']=add(fly(ret('90_08',1.15,2.85),.45,1.0),up=.6,hit=1.2)
    C['twist']=add(fly(ret('85_02',3.35,6.5),.95,1.6),up=1.1,hit=1.78)
    C['spinkick']=add(fly(ret('88_06',0,1.75),.50,.85),up=.7,hit=1.05)
    C['kicks']=add(dance(ret('90_30',3.7,10.2)),hit=.9)
    C['toprock']=dance(ret('85_14',1.4,9.4))
    C['whirl']=dance(ret('55_01',0,8.2))
    C['charl']=dance(ret('93_08',0,None))
    C['lindy']=dance(ret('93_06',0,None))
    C['moon']=dance(ret('90_32',.9,6),still=True)
    C['wheel']=add(fly(ret('49_06',.85,3.9),.6,2.0),hit=2.2)
    return C
if __name__=='__main__':
    C=clips()
    for k,c in C.items():info(c,k)
    pack('xm',C)
