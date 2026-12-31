# the poses themselves. always written for the left side of a man of 1.83 m, in metres; the right side is mirrored and women get their own measures
from life8 import *
import life8,cmu
GG='m'
ST=dict(pocket=1.2,couture=1.6,mod=.4,stride=1.3,vogue=.35,back=1.5,collar=1.1,hero=1.2,slouch=1.5,open=.9,up=.5,bow=1.0,think=2.2,hair=1.3,nails=1.4,dust=1.6)
def nz(v):v=np.array(v,float);return v/np.linalg.norm(v)
def fit(v):
    # from the measuring body to this body: same place on the body, other size
    x,y,z=v
    if GG=='m':return [x*.93/.8952,y*.93/.8952,z*.93/.8952]
    kx=np.interp(y,[.80,.95,1.08,1.40,1.62,1.9],[.95,.95,.80,.84,.90,.92]);kx=kx if abs(x)<.24 else kx+(.92-kx)*min(1,(abs(x)-.24)/.15);Y=.9233+(y-.8952)*.848 if y>.8952 else y*1.031;Z=z*(np.interp(y,[.9,1.05,1.16,1.30,1.42],[.86,.80,.90,.98,.80]) if z>0 else 1.)-.062*np.interp(y,[1.22,1.42],[0,1]);k=.93/.9233;return [x*kx*k,Y*k,Z*k]
def H_(s,at,d,palm,pole=(.6,-.5,-.6),an='Pelvis',g='soft',tip=0.,sp=.5,n=1.):
    sg=1 if s=='L' else -1;d=nz(d);at=fit(np.array(at,float));at=np.array(at)-d*tip*(1 if GG=='m' else .92);return{'h'+s:[sg*at[0],at[1],at[2],sg*pole[0],pole[1],pole[2]],'o'+s:(sg*d[0],d[1],d[2],sg*palm[0],palm[1],palm[2]),'a'+s:an,'g'+s:g,'s'+s:sp,'n'+s:n}
def W_(s,k=1.,turn=0.,rel=None,out=None,heel=0.,hd=(0,0,0),pitch=0.,dy=-.012,knee=None):
    # the weight on one leg: this hip goes out and up, the shoulders answer the other way, the other knee is soft
    sg=-1 if s=='R' else 1;m=GG=='m';k=k*(.62 if m else 1.);o='R' if s=='L' else 'L';rel=(.07 if m else .11) if rel is None else rel;out=(.17 if m else .12) if out is None else out;st=.085 if m else .045
    kn=(-sg*(.42 if m else .10) if knee is None else -sg*knee)
    return{'hip':[sg*.056*k,dy,0],'pel':[0,turn*.45,sg*.095*k],'sp':[pitch,turn*.55,-sg*.165*k],'hd':[hd[0],hd[1],hd[2]+sg*.05*k],'f'+s:[sg*st,.088,-.03,sg*.22,0,1],'f'+o:[-sg*out,.088,rel,kn,0,1],'t'+o:(heel,0,0),'t'+s:(0,0,0)}
def B_(w=.13,**k):
    # both legs carry
    r={'hip':[0,-.014,0],'pel':[0,0,0],'sp':[0,0,0],'hd':[0,0,0],'fL':[w,.088,.02,.35,0,1],'fR':[-w,.088,-.01,-.35,0,1]};r.update(k);return r
hip=lambda s,**k:H_(s,(.205,1.035,-.015),(-.22,-.42,.88),(-1,-.05,-.22),(.95,.0,-.62),g=k.pop('g','waist'),**k)
back=lambda s:H_(s,(.175,1.03,-.085),(-.55,-.45,-.60),(-.65,.0,.75),(.9,-.05,-.75),g='waist')
pocket=lambda s:H_(s,(.152,.962,.052),(-.16,-.98,.02),(-1,.12,-.10),(.80,-.10,-.60),g='pocket',sp=.1,n=.3)
hang=lambda s,z=.03,x=.265:H_(s,(x,.86,z),(-.02,-.96,.28),(-1,-.05,.10),(.5,-.1,-.9),g='soft',an='Spine2')
lapel=lambda s,y=1.35:H_(s,(.075,y,.158),(-.52,.82,.10),(.0,-.12,-1),(.75,-.75,.05),an='Spine2',g='pinch',tip=.150,n=.4)
def poses(g):
    global GG;GG=g;m=g=='m';F=lambda a,b:b if m else a;P={}
    base='f_idle_neutral_04' if not m else 'm_idle_neutral_05';b2='f_idle_neutral_08' if not m else 'm_idle_neutral_03'
    st=lambda n,a=1:(lambda nt:loop(center(rec(n,a,a+(nt+12)/FPS)),12) if (nt+12)/FPS<14 else resamp(loop(center(rec(n,a,a+14)),12),nt))
    still=st(base)
    # 1 hands in the pockets: it rocks, one hand comes out to say something, and goes back
    P['pocket']=keyed(still,[({**W_('R',.8,-.06,hd=(.03,-.05,0)),**pocket('L'),**pocket('R'),'clL':(0,0,.05),'clR':(0,0,-.05)},1.1,2.6),({**W_('L',.7,.08,hd=(.0,.16,0)),**pocket('L'),**pocket('R')},1.2,1.9),({**W_('L',.7,.02,hd=(-.02,-.04,0)),**H_('L',(.36,1.13,.27),(.42,.12,.90),(-.35,.92,.0),(.6,-.8,-.2),an='Spine2',g='open'),**pocket('R'),'clL':(0,0,.10)},.75,.55),({**W_('L',.7,.0,hd=(.03,.02,0)),**H_('L',(.33,1.08,.25),(.25,-.10,.96),(-.5,.85,.0),(.6,-.8,-.2),an='Spine2',g='soft'),**pocket('R')},.45,.35),({**W_('L',.6,.04,hd=(.05,.10,0)),**pocket('L'),**pocket('R')},.95,1.6)],3)
    # 2 the quiet turn of the big houses
    P['couture']=keyed(st(b2,3),[({**W_('R',1.1,-.42,hd=(-.07,.30,0),heel=.25,rel=.14),**hip('L'),**H_('R',(.40,1.02,.12),(.50,-.62,.60),(-.45,-.75,-.2),(.7,-.25,-.7),an='Spine2',g='fan')},1.5,2.0),({**W_('R',1.1,-.34,hd=(-.10,.20,0),heel=.25,rel=.14),**hip('L'),**H_('R',(.045,1.42,.125),(-.72,.60,.18),(-.1,-.15,-1),(.8,-.6,.1),an='Spine2',g='fan',tip=.165)},1.35,1.5),({**W_('L',1.0,.36,hd=(-.05,-.36,0),heel=.2,rel=.12),**H_('L',(.33,.97,-.02),(.45,-.80,.35),(-.6,-.45,.2),(.7,-.2,-.8),an='Spine2',g='fan'),**H_('R',(.05,1.42,.125),(-.72,.60,.18),(-.1,-.15,-1),(.8,-.6,.1),an='Spine2',g='fan',tip=.165)},1.6,1.4),({**W_('L',.9,.18,hd=(-.08,-.06,0),heel=.2),**back('L'),**H_('R',(.43,1.12,.16),(.72,-.25,.62),(-.2,-.95,.0),(.6,-.5,-.6),an='Spine2',g='fan')},1.3,1.2)],5)
    # 3 London 1966: knees in, hands flat out, the head goes tick, tick
    kin={'fL':[.135,.088,.03,-.35,0,1],'fR':[-.135,.088,.03,.35,0,1],'tL':(0,-.18,0),'tR':(0,.18,0)}
    mo=lambda r,h,lo=0.:{**kin,'hip':[r*.35,-.020-lo,0],'pel':[0,-r*.7,r*.9],'sp':[.02,r*.9,-r*1.5],'hd':[.03,r*1.2,h]}
    fl=lambda s,y=.98,x=.36:H_(s,(x,y,.03),(.93,.12,.32),(.10,-1,.0),(.35,-.35,-1),an='Spine2',g='flat',sp=.6)
    P['mod']=keyed(still,[({**mo(.10,.20),**fl('L'),**fl('R')},.34,.62),({**mo(-.10,-.20),**fl('L',1.02),**fl('R',.96)},.34,.62),({**mo(.10,.12,.02),**fl('L'),**H_('R',(.128,1.70,.075),(-.02,.96,.06),(-1,.0,-.15),(.95,-.5,.1),an='Head',g='open',tip=.12)},.36,.70),({**mo(-.10,-.16),**fl('L',1.0),**H_('R',(.150,1.72,.070),(.10,.96,.06),(-1,.1,-.1),(.95,-.5,.1),an='Head',g='flat',tip=.12)},.34,.62),({**mo(.08,.18,.01),**hip('L'),**hip('R')},.36,.80),({**mo(-.10,-.20),**hip('L'),**hip('R')},.34,.70)],7,over=.09,dl=(0,.02,.05,.03,.07))
    # 4 big stride: the weight rolls from the front foot to the back foot
    P['stride']=keyed(still,[({'hip':[.0,-.075,.075],'pel':[.05,.20,0],'sp':[-.03,-.26,0],'hd':[-.03,.04,0],'fL':[.09,.088,.36,.15,0,1],'fR':[-.10,.088,-.34,-.15,0,1],'tR':(.62,0,0),**H_('L',(.30,.93,-.20),(-.1,-.85,-.35),(-1,.1,.1),(.4,.0,-1),an='Spine2',g='soft'),**H_('R',(.235,1.04,.24),(-.15,-.45,.90),(-1,-.15,-.1),(.6,-.6,-.6),an='Spine2',g='half')},1.2,1.7),({'hip':[0,-.055,-.03],'pel':[-.02,.14,0],'sp':[-.06,-.05,0],'hd':[-.02,.24,.03],'fL':[.09,.088,.36,.15,0,1],'fR':[-.10,.088,-.34,-.15,0,1],'tR':(.25,0,0),'tL':(0,0,0),**H_('L',(.31,.90,-.05),(-.05,-.95,.1),(-1,.1,.1),(.4,.0,-1),an='Spine2',g='soft'),**H_('R',(.29,.92,.05),(-.05,-.93,.25),(-1,-.1,.1),(.6,-.3,-.8),an='Spine2',g='soft')},1.3,1.2),({'hip':[.0,-.085,.085],'pel':[.05,.22,0],'sp':[-.02,-.30,0],'hd':[-.05,-.14,0],'fL':[.09,.088,.36,.15,0,1],'fR':[-.10,.088,-.34,-.15,0,1],'tR':(.66,0,0),**hip('L'),**H_('R',(.24,1.00,.22),(-.12,-.55,.85),(-1,-.15,-.1),(.6,-.6,-.6),an='Spine2',g='soft')},1.2,1.6)],9)
    # 5 vogue: every beat another picture, sharp and then still
    hi=lambda s,x=.03,y=1.99:H_(s,(x,y,.02),(-.86,.42,.10),(.0,.35,1),(1,.2,.05),an='Spine2',g='fan',sp=.7)
    jaw=lambda s:H_(s,(.105,1.625,.105),(-.38,.88,.10),(-.75,-.25,-.55),(.9,-.8,.25),an='Head',g='fan',tip=.155)
    chin=lambda s:H_(s,(-.03,1.565,.125),(-.97,.10,.10),(.0,-1,-.1),(.9,-.55,.1),an='Head',g='flat',tip=.120)
    side=lambda s:H_(s,(.62,1.40,.05),(.80,.60,.05),(.55,-.80,.1),(.0,-1,-.4),an='Spine2',g='open',sp=.9)
    v=lambda s,t,h,k=1.:W_(s,k,t,hd=h,heel=.3)
    P['vogue']=keyed(still,[({**v('R',-.12,(-.08,-.12,.0)),**hi('L'),**jaw('R')},.26,.62),({**v('L',.14,(-.08,.14,.0)),**jaw('L'),**hi('R')},.26,.62),({**v('L',.0,(-.04,.0,.0),.8),**H_('L',(.125,1.74,.08),(-.05,1,.02),(-1,.0,.05),(.9,-.6,.1),an='Head',g='flat',tip=.150),**chin('R')},.24,.70),({**v('R',-.22,(-.04,.34,.0)),**side('L'),**hip('R')},.28,.62),({**v('L',.22,(-.04,-.34,.0)),**hip('L'),**side('R')},.28,.62),({**v('R',.0,(-.16,.0,.0),.9),**hi('L',-.02,2.03),**hi('R',.0,1.95)},.30,.75),({**v('L',.10,(-.05,-.18,.0)),**H_('L',(.03,1.62,-.115),(-.80,.10,-.45),(-.3,.0,.95),(1,.45,.25),an='Head',g='soft',tip=.13),**hip('R')},.32,.80),({**v('R',-.10,(.02,-.05,.0)),**H_('L',(.29,1.05,.20),(.35,-.55,.75),(-.6,-.6,.2),(.8,-.4,-.6),an='Spine2',g='fan'),**hip('R')},.80,.55)],11,over=.10,dl=(0,.0,.03,.02,.05))
    # 6 seen from behind, over the shoulder
    P['back']=keyed(st(b2,3),[({**W_('R',1.1,.16,hd=(.0,.62,-.04),heel=.25,rel=.08),**hip('L'),**hang('R',-.02)},1.3,2.4),({**W_('R',1.0,.02,hd=(-.02,.05,.0),heel=.25,rel=.08),**hip('L'),**H_('R',(.02,1.60,-.13),(-.55,-.62,-.35),(-.2,.1,1),(1,.35,.2),an='Head',g='soft',tip=.14)},1.0,.35),({**W_('R',1.0,.0,hd=(-.06,-.10,.0),heel=.25,rel=.08),**hip('L'),**H_('R',(.20,1.50,-.14),(.35,-.80,-.35),(-.3,.2,1),(1,.1,-.1),an='Spine2',g='open')},.7,.25),({**W_('L',1.0,.22,hd=(.03,.66,-.02),heel=.2,rel=.08),**hip('L'),**hang('R',-.03)},1.2,2.2)],13)
    # 7 the collar, the cuff, and straight again
    cuffL=H_('L',(.045,1.10,.275),(-.90,-.12,.25),(.05,-.75,-.65),(.8,-.75,-.1),an='Spine2',g='half')
    P['collar']=keyed(still,[({**W_('R',.8,-.08,hd=(-.02,.12,0)),**pocket('L'),**lapel('R')},1.0,.9),({**W_('R',.8,-.08,hd=(-.04,.05,0)),**pocket('L'),**lapel('R',1.32)},.22,.18),({**W_('R',.8,-.06,hd=(-.03,.0,0)),**pocket('L'),**lapel('R',1.36)},.24,.55),({**B_(.12,sp=[.02,.05,.0],hd=[.16,.10,.03]),**cuffL,**H_('R',(-.125,1.125,.295),(-.80,-.05,.12),(.0,-.70,-.70),(.8,-.7,-.1),an='Spine2',g='pinch',tip=.14)},1.0,.55),({**B_(.12,sp=[.02,.03,.0],hd=[.18,.06,.03]),**cuffL,**H_('R',(-.085,1.115,.295),(-.80,-.05,.12),(.0,-.70,-.70),(.8,-.7,-.1),an='Spine2',g='pinch',tip=.14)},.28,.40),({**W_('L',.8,.06,hd=(-.02,-.08,0)),**lapel('L',1.34),**lapel('R',1.34)},.95,.50),({**W_('L',.8,.04,hd=(-.04,-.02,0)),**lapel('L',1.17),**lapel('R',1.17)},.55,.45)],15)
    # 8 the hero: wide, awake, fists that open and close
    arm=lambda s,g_,x=.36,y=.93:H_(s,(x,y,.06),(-.12,-.90,.35),(-1,-.1,.15),(.75,.0,-.75),an='Spine2',g=g_)
    w=F(.17,.235)
    P['hero']=keyed(still,[({**B_(w,hip=[0,-.045,0],sp=[-.07,0,0],hd=[-.04,0,0]),**arm('L','half'),**arm('R','half')},1.0,1.6),({**B_(w,hip=[.03,-.04,0],pel=[0,.08,0],sp=[-.12,.10,-.03],hd=[-.05,.30,0]),**arm('L','fist',.39,.96),**arm('R','fist',.39,.96),'clL':(0,-.08,.10),'clR':(0,.08,-.10)},.9,1.2),({**B_(w,hip=[-.03,-.05,0],pel=[0,-.08,0],sp=[-.06,-.10,.03],hd=[-.03,-.32,0]),**arm('L','soft'),**arm('R','fist',.37,.94)},1.0,1.3),({**B_(w,hip=[0,-.055,.01],sp=[-.03,0,0],hd=[.05,0,0]),**arm('L','fist',.35,.91),**arm('R','soft',.35,.91)},.9,1.0)],17)
    # 9 slouch: one pocket, tired shoulders, a hand at the neck
    sl=dict(clL=(0,.06,-.10),clR=(0,-.06,.10))
    def S_(s,**k):
        r=W_(s,.9,**k);r['hip']=[r['hip'][0],-.022,.055];r['pel']=[-.15,r['pel'][1],r['pel'][2]];r['sp']=[.19,r['sp'][1],r['sp'][2]];return{**r,**sl}
    P['slouch']=keyed(still,[({**S_('R',hd=(.10,-.10,.05)),**hang('L',.06,.25),**pocket('R')},1.3,2.4),({**S_('R',hd=(.20,.14,-.10)),**H_('L',(.035,1.55,-.095),(-.72,.05,-.55),(-.3,.05,.95),(1,.25,.35),an='Head',g='soft',tip=.13),**pocket('R')},1.0,.35),({**S_('R',hd=(.18,.10,-.08)),**H_('L',(.05,1.51,-.10),(-.72,-.10,-.55),(-.3,.05,.95),(1,.2,.35),an='Head',g='half',tip=.13),**pocket('R')},.32,.28),({**S_('L',hd=(.06,.12,.0)),**pocket('L'),**pocket('R')},1.2,1.9)],19)
    # 10 the jacket opens, so everybody sees the lining
    edge=lambda s,x,y,z:H_(s,(x,y,z),(-.45,-.10,-.75),(-.55,.0,.35),(.85,-.55,-.25),an='Spine2',g='pinch',tip=.02,sp=.1)
    P['open']=keyed(still,[({**W_('R',.6,-.05,hd=(.04,0,0)),**edge('L',.13,1.16,.235),**edge('R',.13,1.16,.235)},.9,.45),({**W_('R',.8,-.20,hd=(-.04,.22,0),pitch=-.05),**edge('L',.33,1.20,.20),**edge('R',.27,1.18,.20)},.75,1.2),({**W_('L',.8,.22,hd=(-.04,-.24,0),pitch=-.05),**edge('L',.27,1.18,.20),**edge('R',.33,1.20,.20)},.9,1.2),({**B_(.11,hd=[.05,0,0]),**edge('L',.12,1.14,.235),**edge('R',.12,1.14,.235)},.7,.35),({**W_('R',.7,.0,hd=(-.02,.04,0)),**hang('L'),**hang('R')},1.0,.9)],21)
    # 11 the finale: arms up, clapping above the head
    up=lambda s,x,y,p=(-.4,0,.9),z=.06:H_(s,(x,y,z),(-.10,.98,.12),p,(1,-.1,-.15),an='Spine2',g='open',sp=.9)
    bo=lambda r,lo,h=0:B_(.13,hip=[r*.03,-.012-lo,0],pel=[0,r*.10,r*.04],sp=[-.07,-r*.05,-r*.08],hd=[-.16,r*.12,h])
    P['up']=keyed(still,[({**bo(1,.02),**up('L',.36,1.93),**up('R',.36,1.93)},.42,.25),({**bo(-1,.0),**up('L',.42,1.88),**up('R',.42,1.88)},.36,.16)]+[({**bo(1,.022),**up('L',.055,1.99,(-1,0,.05)),**up('R',.055,1.99,(-1,0,.05))},.22,.05),({**bo(-1,.0),**up('L',.20,1.96,(-1,0,.15)),**up('R',.20,1.96,(-1,0,.15))},.20,.05)]*4+[({**bo(1,.02,.05),**up('L',.40,1.90),**H_('R',(.30,1.52,.14),(-.1,.85,.4),(-.3,-.35,.9),(.9,-.5,-.2),an='Spine2',g='fist')},.40,.45),({**bo(-1,.0,-.05),**up('L',.38,1.95),**up('R',.34,1.97)},.36,.45)],23,over=.05,dl=(0,.03,.05,.02,.06))
    # 12 thank you: hand on the heart, a bow, a kiss for the front row
    heart=lambda s:H_(s,(-.045,1.345,.150),(-.88,.36,.05),(.0,.05,-1),(.75,-.75,.05),an='Spine2',g='flat',tip=.150)
    P['bow']=keyed(still,[({**B_(.085,hd=[.02,0,0]),**hang('L'),**heart('R')},1.0,.8),({**B_(.085,hip=[0,-.018,-.085],pel=[.32,0,0],sp=[.52,0,0],hd=[.16,0,0]),**back('L'),**heart('R')},1.15,.85),({**B_(.085,sp=[-.05,0,0],hd=[-.07,.05,0]),**hang('L'),**heart('R')},1.1,.35),({**B_(.10,hd=[.0,.0,0]),**hang('L'),**H_('R',(.005,1.600,.150),(-.55,.72,-.10),(-.2,-.1,-1),(.9,-.75,.1),an='Head',g='pinch',tip=.165)},.62,.22),({**W_('L',.8,-.10,hd=(-.05,-.10,0),pitch=-.03),**hang('L'),**H_('R',(.40,1.47,.37),(.30,.55,.72),(-.35,.45,.75),(.7,-.8,-.3),an='Spine2',g='open',sp=.9)},.55,.70),({**W_('L',.7,.0),**hang('L'),**hang('R')},1.0,1.1)],25)
    # ---- the ones that were really recorded
    arms=lambda c,o,ss='LR',w=1.:take(c,o,[x for s in ss for x in ARM(s)],w)
    if m:
        P['shift']=loop(center(rec('m_idle_neutral_03',2,17.8)),12);P['power']=loop(center(rec('m_idle_neutral_08',33.0,42.6)),12)
        n=int(12*FPS);bb=loop(center(rec('m_idle_neutral_08',22.2,26.9)),10);P['arms']=arms(loop(center(rec('m_idle_neutral_06',8,8+(n+12)/FPS)),12),swing(rec('m_idle_neutral_08',22.7,26.6),n,1))
        P['think']=loop(rec('m_gestic_thoughtful_01',2.0,11.6),12);h=chain([rec('m_idle_touch_hair_01',0,None),rec('m_idle_neutral_04',4,8.5),rec('m_idle_scratch_head_01',0,None),rec('m_idle_neutral_04',14,18)],10);P['hair']=loop(h,10)
        c=loop(center(rec('m_idle_waiting_01',10.9,20.9)),12);o=loop(rec('m_idle_neutral_04',5,15),12);P['hip']=arms(c,o,'R')
        P['dust']=loop(chain([rec('m_idle_dust_01'),rec('m_idle_neutral_04',4,6.5),rec('m_idle_dust_02'),rec('m_idle_neutral_04',9,11.5)]),10);P['laugh']=loop(chain([rec('m_gestic_laugh_loud',0,9.5),rec('m_gestic_laugh_low',1.2,10.5)],12),12);P['say']=loop(chain([rec('m_gestic_talk_relaxed_02',1,17)]),12)
        P['groove']=loop(center(rec('m_dancing_neutral',1.0,13.0)),12);P['sit']=loop(rec('m_sit_chair_idle_relaxed_01',2,16),12);P['nails']=None
    else:
        P['shift']=loop(center(rec('f_idle_neutral_08',2,17.8)),12);P['power']=loop(center(rec('f_idle_waiting_01',16.5,30.0)),12)
        n=int(12*FPS);P['arms']=arms(loop(center(rec('f_idle_neutral_08',12,12+(n+12)/FPS)),12),swing(rec('m_idle_neutral_08',22.7,26.6),n,1))
        P['think']=loop(chain([swing(rec('f_gestic_thoughtful_01',1.6,6.6),int(9*FPS),1)]),1);P['hair']=loop(chain([rec('f_idle_touch_hair_01'),rec('f_idle_neutral_09',.9,7.6),rec('f_idle_neutral_04',5,7.5)],8),8)
        P['hip']=loop(chain([rec('f_idle_neutral_06',23.0,31.0),rec('f_idle_neutral_06',11.0,14.3)],10),10)
        P['dust']=loop(chain([rec('f_idle_dust_01'),rec('f_idle_neutral_09',.9,7.6)]),10);P['laugh']=loop(chain([rec('f_gestic_laugh_loud'),rec('f_gestic_laugh_low',.5,8.5)],12),12);P['say']=loop(rec('f_gestic_talk_self-assured_02',6,22),12)
        P['groove']=loop(center(rec('f_dancing_neutral',1.5,13.5)),12);P['sit']=loop(rec('f_sit_chair_idle_neutral_02',2,17),12);P['nails']=loop(chain([rec('f_idle_finger nail_01'),rec('f_idle_move_01'),rec('f_idle_finger nail_01',.6,4.6)],8),8)
    c=P['sit'];_,X=fk(c['q'],c['p'],cmu.B);c['p'][:,1]-=min(X['L Foot'][:,1].min(),X['R Foot'][:,1].min())-.10
    return{k:v for k,v in P.items() if v is not None}
if __name__=='__main__':
    import pickle
    for g in sys.argv[1]:
        use(g);R=poses(g);pickle.dump(R,open(f'/home/claude/work/v9/mv/poses_{g}.pkl','wb'));print(g,{k:round(len(v['q'])/FPS,1) for k,v in R.items()},flush=True)
    # into the app: one file for women, one for men. the last picture is the first one again
    if len(sys.argv)>2:
        for g in sys.argv[1]:
            use(g);R=pickle.load(open(f'/home/claude/work/v9/mv/poses_{g}.pkl','rb'));C={}
            for k,c in R.items():
                q=np.concatenate([c['q'],c['q'][:1]]);C['v_'+k]=dict(q=cont(q),p=np.concatenate([c['p'],c['p'][:1]]),fps=FPS,ev={'s':ST.get(k,0)})
            cmu.pack(g+'3',C)
