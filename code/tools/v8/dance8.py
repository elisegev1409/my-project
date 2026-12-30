# dances. nine were recorded from real people; the seven of 2020 to 2026 are our own steps on top of a real person who grooves
import life8;life8.FPS=30
from life8 import *
import poses8
from poses8 import H_,W_,B_,nz
FPS=life8.FPS
def rec30(name,a=0,b=None):
    d=np.load('/home/claude/work/v8/mv30/'+name+'.npz',allow_pickle=True);n=[str(x) for x in d['n']];i=[n.index(x) for x in MN];q=d['q'][:,i].astype(float);k=cmu.B['hip']/float(d['hip']);p=d['p'].astype(float)*k;i0=int(round(a*30));i1=len(q) if b is None else min(len(q),int(round(b*30))+1);q=q[i0:i1].copy();q/=np.linalg.norm(q,axis=-1,keepdims=True);return dict(q=cont(q),p=p[i0:i1].copy())
def best(name,beats,bpm,lo=1.0,hi=None):
    # the part of the recording whose end looks most like its beginning, so it can go round
    c=rec30(name);n=int(round(beats*1800/bpm));G,X=fk(c['q'],c['p'],cmu.B);K=np.concatenate([X[x]-X['Pelvis']*np.array([1,0,1]) for x in('L Foot','R Foot','L Hand','R Hand','Head','L Calf','R Calf')],1);V=np.gradient(gauss(K,1.5),axis=0)*4;F=np.concatenate([K,V],1);e=None
    hi=len(K)/30-1.0 if hi is None else hi
    for a in range(int(lo*30),int(hi*30)-n-14):
        s=np.linalg.norm(F[a:a+12]-F[a+n:a+n+12])
        if e is None or s<e[0]:e=(s,a)
    a=e[1];print('  best',name,round(a/30,2),'to',round((a+n)/30,2),'gap',round(float(e[0]),2));return loop(center(rec30(name,a/30,(a+n+12)/30-1/30)),12)
def on(name,beats,bpm,nt,**k):
    c=best(name,beats,bpm,**k);return resamp(dict(q=np.concatenate([c['q'],c['q'][:1]]),p=np.concatenate([c['p'],c['p'][:1]])),nt+1)
def go(name,srcbeats,srcbpm,bpm,seq,seed,calm=.55,over=.06,**k):
    # seq: [(counts, pose, how quick)]. legs and hips stay those of the recording, arms and chest follow the counts
    b=60/bpm;keys=[]
    for s in seq:
        n,po=s[0],s[1];m=s[2] if len(s)>2 else .62;mv_=min(n*b,m*b if n>=1 else n*b*.8);keys.append((po,mv_,n*b-mv_))
    nt=length(keys);c=on(name,srcbeats,srcbpm,nt,**k);c=cut(c,0,nt)
    # the arms of the recording rest, so only our own steps are seen there; the back keeps a part of its groove
    for x in('Spine1','Spine2','Head','Neck'):
        i=MN.index(x);m_=c['q'][:,i].mean(0);m_/=np.linalg.norm(m_);c['q'][:,i]=slerp(np.repeat(m_[None],nt,0),c['q'][:,i],calm*np.ones(nt))
    r=keyed_arms(c,keys,seed,over);r['bpm']=bpm;return r
def keyed_arms(c,keys,seed,over):
    # like keyed(), but the feet are left alone
    import types
    src=life8.keyed.__code__
    return KA(lambda nt:c,keys,seed,1.,(0,.02,.04,.03,.07),over)
import inspect
_s=inspect.getsource(life8.keyed);_a=_s.index("    # the feet stand where they stand");_b=_s.index("    # the hands: every key says");_s=(_s[:_a]+_s[_b:]).replace('def keyed(','def KA(');exec(_s,life8.__dict__);KA=life8.KA
# ---- arms, for the left side; every one can also be done by the right
S2='Spine2'
fold=lambda s:H_(s,(-.085,1.385,.165),(-.80,.55,-.02),(0,-.1,-1),(.75,-.7,.1),an=S2,g='flat',tip=.15)          # hand on the other shoulder
chest=lambda s:H_(s,(.03,1.30,.165),(-.95,.12,.05),(0,.0,-1),(.8,-.5,.0),an=S2,g='flat',tip=.15)
hipH=lambda s:H_(s,(.205,1.035,-.015),(-.22,-.42,.88),(-1,-.05,-.22),(.95,.0,-.62),g='waist')
out=lambda s,y=1.38,x=.62:H_(s,(x,y,.12),(.92,.10,.25),(.05,-1,.05),(.1,-.9,-.5),an=S2,g='open',sp=.8)
front=lambda s,x=.16,y=1.30,g='fist':H_(s,(x,y,.50),(-.05,.05,1),(-.5,-.85,.0),(.6,-.7,-.2),an=S2,g=g)
low=lambda s,x=.30,z=.10,g='fist':H_(s,(x,.90,z),(-.05,-.85,.45),(-1,-.1,.1),(.6,-.2,-.8),an=S2,g=g)
clap=lambda s,y=1.20:H_(s,(.028,y,.36),(-.12,.75,.65),(-1,.0,.0),(.8,-.6,-.1),an=S2,g='flat',tip=.09)
over=lambda s,x=.12,y=1.98:H_(s,(x,y,.10),(-.15,.95,.15),(-.3,.1,1),(1,-.1,-.1),an=S2,g='open',sp=.8)
pointU=lambda s,x=.34,y=1.86:H_(s,(x,y,.14),(.25,.94,.20),(-.4,.1,.9),(.9,-.4,-.3),an=S2,g='point')
pointF=lambda s,x=.12:H_(s,(x,1.36,.56),(-.05,.05,1),(-.2,-1,.0),(.6,-.8,-.1),an=S2,g='point')
head=lambda s:H_(s,(.075,1.80,-.03),(-.80,.42,-.25),(-.3,-.75,-.2),(1,.15,.25),an='Head',g='soft',tip=.15)
elbow=lambda s,swing=0.:H_(s,(.46+swing*.13,1.20,.05),(swing*.55,-.95,.05),(-.2,.0,-1),(.55,.9,-.15),an=S2,g='soft')     # elbow high, the forearm hangs
stiff=lambda s,y=1.36:H_(s,(.19,y,.56),(.0,-.15,1),(.0,-1,-.1),(.7,-.3,.0),an=S2,g='soft')
roll=lambda s,u:H_(s,(.02,1.22+.085*np.sin(u),.31+.085*np.cos(u)),(-.96,.05,.15),(.05,-1,.1),(.85,-.55,-.1),an=S2,g='fist')
belt=lambda s:H_(s,(.105,1.00,.170),(-.30,-.85,.05),(-.2,.05,-1),(.9,-.1,-.3),an='Pelvis',g='half')
brim=lambda s:H_(s,(.06,1.76,.115),(-.90,.30,.10),(.0,-.85,-.35),(1,-.35,.25),an='Head',g='flat',tip=.13)
push=lambda s,x=.22,y=1.30:H_(s,(x,y,.48),(.05,.80,.45),(.0,-.4,1),(.8,-.55,-.2),an=S2,g='open',sp=.8)
side=lambda s,y=1.02:H_(s,(.50,y,.12),(.65,-.30,.55),(-.1,-1,.0),(.5,-.5,-.8),an=S2,g='open',sp=.7)
fan=lambda s,x=.30,y=1.52:H_(s,(x,y,.26),(-.10,.95,.25),(-.75,.05,.6),(.8,-.6,-.2),an=S2,g='fan')
def b(dy=0.,dx=0.,tw=0.,ti=0.,lean=0.,hy=0.,hz=0.,hp=0.,**k):
    # the body on a count: down, to the side, turned, tilted, leaning; and the head
    return{'hip':[dx,-dy,0],'pel':[0,-tw*.5,ti*.6],'sp':[lean,tw,-ti],'hd':[hp,hy,hz],**k}
L,R='L','R'
def own():
    D={};q=.5
    # 2020: fast arms in front of a phone, everything in one square metre
    D['y20']=lambda:go('f_dancing_silly',16,112,120,[(1,{**b(.02,.02,.10,.05),**fold(R),**low(L)}),(1,{**b(.03,-.02,-.10,-.05),**fold(R),**fold(L)}),(1,{**b(.05,.03,0,.08),**hipH(R),**hipH(L)}),(1,{**b(.0),**clap(L),**clap(R)},.5),(1,{**b(.02,.03,.22,.06,hy=.2),**out(R),**chest(L)}),(1,{**b(.02,-.03,-.22,-.06,hy=-.2),**out(L),**chest(R)}),(1,{**b(.05,0,.0,0,.12),**front(L),**front(R)},.4),(1,{**b(.03,.02,.10,.05,.05),**front(L,.24,1.18),**low(R,.34)},.5),
        (q,{**b(.02,.045,0,.12,hz=.1),**head(L),**head(R)}),(q,{**b(.02,-.045,0,-.12,hz=-.1),**head(L),**head(R)}),(q,{**b(.05,.045,0,.12,hz=.1),**head(L),**head(R)}),(q,{**b(.05,-.045,0,-.12,hz=-.1),**head(L),**head(R)}),(1,{**b(.09,0,0,0,.16),**low(L,.26,.24,'open'),**low(R,.26,.24,'open')}),(1,{**b(-.01,0,0,0,-.08,hp=-.1),**pointU(L),**pointU(R)}),(1,{**b(.02,.03,.20,.05),**pointF(R),**hipH(L)}),(1,{**b(.02,-.03,-.20,-.05),**pointF(L),**hipH(R)}),(1,{**b(.03,.02),**fold(L),**fold(R)}),(1,{**b(.0,0,0,0,-.05),**out(L,1.5,.55),**out(R,1.5,.55)},.55)],31)
    # 2021: boots on a wooden floor, thumbs in the belt
    D['y21']=lambda:go('m_dancing_neutral',16,137,116,[(1,{**b(.03,.03,.10,.05,hz=.06),**belt(L),**belt(R)}),(1,{**b(.0,-.03,-.10,-.05,hz=-.06),**belt(L),**belt(R)}),(1,{**b(.03,.03,.10,.05,hz=.06),**belt(L),**belt(R)}),(1,{**b(.0),**clap(L,1.28),**clap(R,1.28)},.45),(1,{**b(.03,-.03,-.22,-.05,.05,hy=-.2),**belt(L),**low(R,.36,.0,'open')}),(1,{**b(.0,.03,.22,.05,.05,hy=.2),**low(L,.36,.0,'open'),**belt(R)}),(1,{**b(.03,.0,.0,.0,-.05),**brim(R),**belt(L)}),(1,{**b(.0,.0,.0,.0,.14,hp=.15),**brim(R),**belt(L)}),
        (1,{**b(.05,.04,.18,.08),**pointU(R,.30,1.75),**belt(L)}),(1,{**b(.05,-.04,.10,-.08),**elbow(R,.6),**belt(L)}),(1,{**b(.05,.04,.18,.08),**pointU(R,.30,1.75),**belt(L)}),(1,{**b(.05,-.04,-.10,-.08),**belt(R),**belt(L)}),(1,{**b(.07,0,0,0,.18),**low(L,.18,.22,'open'),**low(R,.18,.22,'open')},.5),(1,{**b(.0),**clap(L,1.35),**clap(R,1.35)},.45),(2,{**b(.02,.02,.0,.03,-.04,hp=-.05),**belt(L),**brim(R)},.9)],33)
    # 2022: a face of stone and arms like a doll
    D['y22']=lambda:go('m_dancing_neutral',16,137,120,[(1,{**b(.0,.0,.0,.0,hz=.16),**elbow(L,-.8),**elbow(R,.8)},.4),(1,{**b(.0,.0,.0,.0,hz=.16),**elbow(L,.8),**elbow(R,-.8)},.7),(1,{**b(.0,.0,.0,.0,hz=-.16),**elbow(L,-.8),**elbow(R,.8)},.7),(1,{**b(.0,.0,.0,.0,hz=-.16),**elbow(L,.8),**elbow(R,-.8)},.7),(1,{**b(.02,.0,.30,.0,hy=-.3),**stiff(L),**stiff(R)},.35),(1,{**b(.02,.0,-.30,.0,hy=.3),**stiff(L),**stiff(R)},.35),(1,{**b(.03,.0,.0,.0),**stiff(L,1.55),**stiff(R,1.10)},.3),(1,{**b(.03,.0,.0,.0),**stiff(L,1.10),**stiff(R,1.55)},.3),
        (2,{**b(.02,.03,.12,.10,hz=.2),**fan(L,.16,1.62),**low(R,.32,.05,'flat')},.6),(2,{**b(.02,-.03,-.12,-.10,hz=-.2),**fan(R,.16,1.62),**low(L,.32,.05,'flat')},.6),(1,{**b(.05,.0,.0,.0,.20,hp=.25),**low(L,.22,.22,'soft'),**low(R,.22,.22,'soft')},.5),(1,{**b(.0,.0,.0,.0,-.04),**low(L,.30,.0,'flat'),**low(R,.30,.0,'flat')},.3),(1,{**b(.0,.0,.0,.0,hy=.5),**low(L,.30,.0,'flat'),**low(R,.30,.0,'flat')},.25),(1,{**b(.0,.0,.0,.0,hy=.0),**elbow(L,0),**elbow(R,0)},.5)],35,calm=.25)
    # 2023: slow and low, the hips do the talking
    D['y23']=lambda:go('f_dancing_affective',8,57,112,[(2,{**b(.06,.045,.10,.14,hz=.08),**hipH(R),**over(L,.30,1.80)},1.4),(2,{**b(.06,-.045,-.10,-.14,hz=-.08),**hipH(R),**over(L,.20,1.86)},1.4),(1,{**b(.07,.04,.12,.10),**chest(R),**side(L)},.8),(1,{**b(.07,-.04,-.12,-.10),**side(R),**chest(L)},.8),(2,{**b(.09,.0,.0,.0,.10,hp=.08),**low(L,.22,.24,'soft'),**low(R,.22,.24,'soft')},1.2),
        (2,{**b(.05,-.045,-.12,-.14,-.05,hz=-.08),**head(L),**hipH(R)},1.4),(2,{**b(.05,.045,.12,.14,-.05,hz=.08),**head(R),**hipH(L)},1.4),(1,{**b(.06,.02,.16,.05),**side(L,1.12),**side(R,.98)},.7),(1,{**b(.06,-.02,-.16,-.05),**side(L,.98),**side(R,1.12)},.7),(2,{**b(.04,.0,.0,.0,-.08,hp=-.08),**fan(L,.24,1.40),**fan(R,.24,1.40)},1.2)],37,calm=.8)
    # 2024: bright summer pop. squeeze it, throw it up, steer
    ball=lambda s,x=.09,y=1.28:H_(s,(x,y,.38),(-.25,.35,.90),(-1,.0,.1),(.8,-.6,-.1),an=S2,g='half')
    D['y24']=lambda:go('f_dancing_aggressive',16,150,126,[(1,{**b(.03,.03,.10,.06),**ball(L),**ball(R)}),(1,{**b(.03,-.03,-.10,-.06),**ball(L,.05,1.34),**ball(R,.05,1.22)}),(1,{**b(.05,.0,.0,.0,.10),**ball(L,.05,1.10),**ball(R,.05,1.10)},.5),(1,{**b(-.01,.0,.0,.0,-.08,hp=-.15),**over(L,.22),**over(R,.22)},.6),(1,{**b(.02,.03,.12,.10),**over(L,.34,1.90),**hipH(R)}),(1,{**b(.02,-.03,-.12,-.10),**over(R,.34,1.90),**hipH(L)}),(q,{**b(.02,.02,.05,.05),**clap(L,1.45),**clap(R,1.45)}),(q,{**b(.02,-.02,-.05,-.05),**push(L,.32),**push(R,.32)}),(1,{**b(.02,.02,.05,.05),**clap(L,1.45),**clap(R,1.45)},.45),
        (1,{**b(.04,.02,.22,.05),**front(L,.13,1.42,'half'),**front(R,.13,1.18,'half')},.6),(1,{**b(.04,-.02,-.22,-.05),**front(L,.13,1.18,'half'),**front(R,.13,1.42,'half')},.6),(q,{**b(.04,.02,.12,.05),**front(L,.13,1.42,'half'),**front(R,.13,1.18,'half')}),(q,{**b(.04,-.02,-.12,-.05),**front(L,.13,1.18,'half'),**front(R,.13,1.42,'half')}),(1,{**b(.02,.0,.0,.0),**pointF(L),**pointF(R)},.45),(1,{**b(.03,.03,.10,.08,hz=.12),**chest(L),**chest(R)},.5),(1,{**b(.03,-.03,-.10,-.08,hz=-.12),**out(L,1.22,.58),**out(R,1.22,.58)}),(1,{**b(.0,.0,.0,.0,-.05,hp=-.08),**pointU(L),**hipH(R)},.5)],39)
    # 2025: calm at the front of a boat. nothing can shake you
    rr=[(q,{**b(.03+.01*(i%2),.015*(1 if i%2 else -1),.05*(1 if i%2 else -1),.03),**roll(L,i*np.pi/2*1.0),**roll(R,i*np.pi/2*1.0+np.pi)},1.) for i in range(8)]
    D['y25']=lambda:go('m_dancing_cool',16,138,104,[(2,{**b(.03,.03,.14,.05,hy=.15),**out(L,1.36,.60),**chest(R)},1.6),(2,{**b(.03,-.03,-.14,-.05,hy=-.15),**chest(L),**out(R,1.36,.60)},1.6)]+rr+[(2,{**b(.02,.02,.20,.05,-.05,hy=.25),**brim(R),**hipH(L)},1.0),(2,{**b(.02,-.02,-.10,-.05,-.05,hy=-.35),**brim(R),**out(L,1.20,.55)},1.0),(1,{**b(.02,.0,.0,.0),**fan(R,.20,1.36),**low(L,.30,.0,'soft')},.8),(1,{**b(.02,.0,.0,.0,hz=.08),**out(R,1.44,.52),**low(L,.30,.0,'soft')},.8),(2,{**b(.03,.0,.0,.0,-.06,hp=-.06),**side(L),**side(R)},1.3)],41,calm=.45)
    # 2026: glide. shoulders, chest, fingers that snap
    D['y26']=lambda:go('m_dancing_cool',16,138,118,[(1,{**b(.04,.03,.16,.06),**side(L,1.10),**hipH(R),'clL':(0,-.10,.14)}),(1,{**b(.04,-.03,-.16,-.06),**hipH(L),**side(R,1.10),'clR':(0,.10,-.14)}),(q,{**b(.05,.02,.0,.0,-.12),**low(L,.30,.02,'half'),**low(R,.30,.02,'half')}),(q,{**b(.05,.02,.0,.0,.10),**low(L,.28,.10,'half'),**low(R,.28,.10,'half')}),(q,{**b(.05,-.02,.0,.0,-.12),**low(L,.30,.02,'half'),**low(R,.30,.02,'half')}),(q,{**b(.05,-.02,.0,.0,.10),**low(L,.28,.10,'half'),**low(R,.28,.10,'half')}),(1,{**b(.03,.03,.20,.08,hy=.2),**fan(L,.34,1.50),**low(R,.30,.05,'soft')},.6),(1,{**b(.05,.02,.10,.04,hy=.1),**fold(L),**low(R,.32,.0,'soft')},.6),(1,{**b(.03,-.03,-.20,-.08,hy=-.2),**fan(R,.34,1.50),**low(L,.30,.05,'soft')},.6),(1,{**b(.05,-.02,-.10,-.04,hy=-.1),**fold(R),**low(L,.32,.0,'soft')},.6),
        (2,{**b(.07,.05,.24,.10,.04,hy=.2),**out(L,1.30,.60),**out(R,1.42,.48)},1.2),(2,{**b(.07,-.05,-.24,-.10,.04,hy=-.2),**out(L,1.42,.48),**out(R,1.30,.60)},1.2),(1,{**b(.03,.0,.0,.0,.06),**clap(L,1.10),**clap(R,1.10)},.5),(1,{**b(.0,.0,.0,.0,-.08,hp=-.08),**front(L,.30,1.45,'open'),**front(R,.30,1.45,'open')},.6),(1,{**b(.05,.02,.08,.05),**chest(R),**side(L,.98)},.7),(1,{**b(.02,.0,.0,.0),**pointF(R),**low(L,.30,.0,'soft')},.45)],43,calm=.7)
    return D
def recorded():
    # whole pieces of the recordings that go round
    use('f');F={'d_heat':best('f_dancing_affective',24,57*2/2),'d_power':best('f_dancing_aggressive',40,150),'d_cool':best('f_dancing_cool',32,150),'d_easy':best('f_dancing_neutral',32,134),'d_silly':best('f_dancing_silly',32,112)}
    use('m');M={'d_street':best('m_dancing_aggressive',16,60),'d_lounge':best('m_dancing_cool',40,138),'d_twostep':best('m_dancing_neutral',32,137),'d_goof':best('m_dancing_silly',32,150)}
    return F,M
if __name__=='__main__':
    import pickle
    if sys.argv[1]=='own':
        for g in 'fm':
            use(g);poses8.GG=g;D=own();C={}
            for k,f in D.items():
                if len(sys.argv)>2 and k not in sys.argv[2].split(','):continue
                c=f();C[k]=c;print(g,k,round(len(c['q'])/30,2),'s',c['bpm'],'bpm',flush=True)
            old=pickle.load(open(f'/home/claude/work/v8/mv/dance_{g}.pkl','rb')) if os.path.exists(f'/home/claude/work/v8/mv/dance_{g}.pkl') else {}
            old.update(C);pickle.dump(old,open(f'/home/claude/work/v8/mv/dance_{g}.pkl','wb'))
    if sys.argv[1]=='rec':
        F,M=recorded();pickle.dump((F,M),open('/home/claude/work/v8/mv/dance_rec.pkl','wb'));print({k:round(len(v['q'])/30,1) for d in(F,M) for k,v in d.items()})
    if sys.argv[1]=='pack':
        BP=dict(d_heat=114,d_power=150,d_cool=150,d_easy=134,d_silly=112,d_street=120,d_lounge=138,d_twostep=137,d_goof=150)
        def out_(nm,R):
            C={}
            for k,c in R.items():
                q=np.concatenate([c['q'],c['q'][:1]]);C['v_'+k]=dict(q=cont(q),p=np.concatenate([c['p'],c['p'][:1]]),fps=30,ev={'b':c.get('bpm') or BP[k]})
            cmu.pack(nm,C)
        for g in 'fm':
            use(g);out_('d1'+g,pickle.load(open(f'/home/claude/work/v8/mv/dance_{g}.pkl','rb')))
        F,M=pickle.load(open('/home/claude/work/v8/mv/dance_rec.pkl','rb'));use('f');h=cmu.MH;use('m');k=h/cmu.MH
        for c in M.values():c['p']=c['p']*k
        use('f');out_('d2',{**F,**M})
