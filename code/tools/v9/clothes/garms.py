# all the clothes: which pattern, which size, which cloth. every cut is made for a man's and for a woman's body
import gar,numpy as np
# (stretch softness, folding stiffness, shrink across, shrink along, weight)
FAB=dict(jersey=(2e-3,2.2e-6,1,1,.19),heavy=(1.5e-3,8e-6,1,1,.28),fleece=(1.5e-3,1.7e-5,1,1,.40),denim=(6e-4,3.0e-5,1,1,.45),canvas=(6e-4,2.0e-5,1,1,.38),nylon=(8e-4,5e-6,1,1,.13),satin=(1e-3,2e-6,1,1,.13),leather=(5e-4,7e-5,1,1,.75),wool=(9e-4,2.4e-5,1,1,.42),poplin=(8e-4,5e-6,1,1,.13),knit=(4e-3,2.0e-5,1,1,.42),rib=(6e-3,4e-5,1,1,.40),stiff=(5e-4,1.4e-4,1,1,.4),crepe=(1.5e-3,2e-6,1,1,.20),padded=(9e-4,7e-5,1,1,.38),gym=(4e-3,5e-6,1,1,.20),flow=(1.5e-3,5e-6,1,1,.20))
def mats(d):return lambda p:FAB[d.get(p.part,d[0])] if isinstance(d.get(p.part,d[0]),str) else d.get(p.part,d[0])
def back(G,lv,t,ex):
    "pushes a hood off the head, onto the back"
    ex[:]=0
    if lv==0 and t<.55:
        k=[i for i,p in enumerate(G.pieces) if p.name in('oL','oR')];m=np.unique(G.w[np.isin(G.PI,k)]);ex[m,2]=-26*np.clip((G.x[m,1]-1.40)/.1,0,1);ex[m,1]=6*(t<.25)
    return ex
def over(off,add=.009,y0=1.10,y1=1.0):
    "over trousers there has to be room for them"
    return lambda G:off+add*np.clip((y0-G.x[:,1])/(y0-y1),0,1)
def shoe(off):
    "the leg ends on a shoe, not on a bare foot"
    return lambda G:off+.014*np.clip((.115-G.x[:,1])/.03,0,1)
KN={'male': np.float64(53.3), 'female': np.float64(55.6)} # from the waist to the knee
TOPS='tee boxy crop long knit turtle hoodie ziphood track wind bomber trucker puffer leather blazer coat shirt camp polo tank blouse kurta'.split()
DRESS='kdress adress maxi'.split()
BOTS='jeans wide cargo jogger chino shorts bshorts mini midi leggings'.split()
ALL=TOPS+DRESS+BOTS+['under']
def make(kind,B,h=2.4):
    M=B.g=='male';q=lambda a,b:a if M else b;T=gar.top;b=dict(sh=q(25,20.6),slope=q(5,4.6),Ad=q(26,22.5),nw=q(9.2,8.6),nf=q(9,8.6),nb=2.1,h=h);o={'offs':over(.0035),'time_':(2.8,1.6,1.1),'damp':.9975}
    def t(m,opt=None,**k):
        a=dict(b);a.update(k);p=dict(o);p.update(opt or {});return T(B,**a),mats(m),p
    slL=q(55.5,47.5) # shoulder seam to wrist
    if kind=='tee':return t({0:'jersey',3:'rib'},W=q(28,24.6),L=q(71,61),sw=q(40,33),sl=q(23,18))
    if kind=='under':return t({0:'jersey',3:'rib'},{'offs':over(.0022,.004)},W=q(25.4,22.8),wa=q(23.2,18.4),wy_=q(43,39),Wh=q(24.6,23.6),L=q(66,57),sw=q(36,31),sl=q(18,16),sh=q(22,18.6))
    if kind=='boxy':return t({0:'heavy',3:'rib'},W=q(32,28.5),L=q(72,64),sh=q(28.5,24.5),slope=q(5.6,5.2),Ad=q(27,24),sw=q(47,41),sl=q(23,20),nh=2.6)
    if kind=='crop':return t({0:'jersey',3:'rib'},W=q(27,23.2),L=q(56,47),sw=q(37,30),sl=q(20,13),nf=q(9.5,10.5))
    if kind=='long':return t({0:'jersey',2:'rib',3:'rib'},W=q(28,24.4),L=q(71,62),sw=q(39,32),cw=q(23,19.5),sl=slL-1.5,cuff=4,cuffw=q(16.6,14.6))
    if kind=='knit':return t({0:'knit',2:'rib',3:'rib'},{'offs':over(.005)},W=q(30,26.5),L=q(63,54),sh=q(26.5,22.5),sw=q(43,37),cw=q(28,24),sl=slL-5,cuff=7,cuffw=q(17,15),hem=6,hemw=q(26,23),nh=2.8)
    if kind=='turtle':return t({0:'knit',2:'rib',3:'rib'},{'offs':over(.0045)},W=q(28,24),L=q(63,54),sw=q(39,33),cw=q(25,21),sl=slL-4.5,cuff=7,cuffw=q(16.8,14.8),hem=6,hemw=q(25.5,22.5),neck='high',nf=q(5.5,5.2),nb=1.6,nw=q(8.4,7.8),nh=8.5,nk=.98)
    if kind=='hoodie':return t({0:'fleece',2:'rib',3:'rib',4:'fleece'},{'offs':over(.005),'time_':(4.2,2.0,.8),'exf':back,'nohead':1},W=q(31,27.5),L=q(63,56),sh=q(27.5,23.4),slope=q(5.4,5),Ad=q(27,24),nw=q(10.2,9.4),nf=8,nb=2,sw=q(46,40),sl=slL-q(6.2,5),cw=q(30,26),cuff=6.5,cuffw=q(17,15),hem=6.5,hemw=q(26.5,23.5),neck=None,hood=q(33,31),capk=1.0)
    if kind=='ziphood':return t({0:'fleece',2:'rib',3:'rib',4:'fleece'},{'offs':over(.008),'time_':(4.2,2.0,.8),'exf':back,'nohead':1},W=q(31,27.5),L=q(61,54),sh=q(27,23),slope=q(5.4,5),Ad=q(27,24),nw=q(10.2,9.4),nf=8.5,nb=2,sw=q(45,39),sl=slL-5,cw=q(30,26),cuff=6.5,cuffw=q(17,15),hem=6.5,hemw=q(27,24),neck=None,hood=q(33,31),capk=1.0,split=True,zipto=.74)
    if kind=='track':return t({0:'heavy',2:'rib',3:'rib'},{'offs':over(.005)},W=q(29.5,25.8),L=q(62,54),sh=q(26,21.8),Ad=q(26.5,23),sw=q(42,35),cw=q(27,23),sl=slL-4.5,cuff=6,cuffw=q(17,15),hem=5.5,hemw=q(26,23.2),neck='stand',nf=q(7.5,7),nh=6,nk=.96,split=True,zipto=1)
    if kind=='wind':return t({0:'nylon',2:'nylon',3:'nylon'},{'offs':over(.006)},W=q(32.5,28.8),L=q(68,59),sh=q(28,24),slope=5.4,Ad=q(28,25),sw=q(48,42),cw=q(32,28),sl=slL-2.5,cuff=2.6,cuffw=q(18.5,16.2),hem=2.6,hemw=q(27,24.2),neck='stand',nf=q(8,7.5),nh=7.5,nk=1.0,split=True,zipto=1)
    if kind=='bomber':return t({0:'nylon',1:'nylon',2:'rib',3:'rib'},{'offs':over(.009),'time_':(3.,1.8,.8)},W=q(30.5,27),L=q(59,51),sh=q(25.5,21.6),slope=4.8,Ad=q(27,23.8),nw=9.5,nf=8.5,nb=2,sw=q(45,38.5),sl=slL-q(4.4,3),cw=q(32,27),cuff=6.5,cuffw=q(17.5,15.4),hem=6.5,hemw=q(26.8,24),neck='stand',nh=4.2,nk=.93,split=True)
    if kind=='trucker':return t({0:'denim',2:'stiff',3:'stiff',4:'denim'},{'offs':over(.009),'time_':(3.,1.8,.8)},W=q(29.5,26),L=q(58,49),sh=q(25,21.2),slope=4.8,Ad=q(26.5,23.4),nw=9.4,nf=8,nb=2,sw=q(43,36.5),sl=slL-2,cw=q(30,26),cuff=5.5,cuffw=q(24,21),hem=4.5,hemw=q(28.4,25),neck='collar',nh=3,nk=1.0,split=True,collar=6.8)
    if kind=='leather':return t({0:'leather',3:'leather',4:'leather'},{'offs':over(.009),'time_':(3.,1.8,.9)},W=q(29,25.4),L=q(63,53),sh=q(24.6,20.8),slope=4.8,Ad=q(26.5,23.2),nw=9.4,nf=8,nb=2,sw=q(42,35.5),sl=slL+3,cw=q(28,24),neck='collar',nh=3,nk=1.0,split=True,collar=7.6)
    if kind=='puffer':return t({0:'padded',2:'nylon',3:'padded'},{'offs':over(.016,.006),'time_':(3.,1.8,.8)},W=q(34,30.5),L=q(62,54),sh=q(27.5,23.4),slope=4.8,Ad=q(29,26),nw=10.4,nf=8.5,nb=2,sw=q(50,44),cw=q(37,33),sl=slL-1.5,cuff=2.4,cuffw=q(19,16.8),hem=2.4,hemw=q(30,27),neck='stand',nh=8.5,nk=1.0,split=True,zipto=1)
    if kind=='blazer':return t({0:'wool',4:'wool'},{'offs':over(.009),'time_':(3.2,1.8,.9)},W=q(29,25.6),Wh=q(29.5,27.5),wa=q(27,22.6),wy_=q(43,38),hy_=q(60,54),hips=q(28.6,26.4),L=q(76,68),sh=q(24.2,20.4),slope=4.4,Ad=q(25.5,22.5),nw=9.0,nf=q(40,35),nb=2,sw=q(40,34),sl=slL+4,cw=q(29,25),neck='collar',nh=2.6,nk=1.0,split=True,zipto='btn',collar=5.0,cg=.34,roll=8.4)
    if kind=='coat':return t({0:'wool',4:'wool'},{'offs':over(.011),'time_':(3.2,1.8,.9)},W=q(31.5,28),Wh=q(36,34),L=q(108,100),sh=q(26,22.2),slope=4.6,Ad=q(27.5,24.5),nw=9.2,nf=q(38,34),nb=2,sw=q(44,38),sl=slL+4.5,cw=q(33,29),neck='collar',nh=2.8,nk=1.0,split=True,collar=6.0,cg=.36,roll=9.6)
    if kind=='shirt':return t({0:'poplin',2:'canvas',3:'canvas',4:'canvas'},W=q(29,25.4),L=q(73,64),tail=4,sh=q(24.6,20.6),Ad=q(26,22.8),nw=8.8,nf=q(8,7.6),nb=2,sw=q(41,34.5),cw=q(28,24),sl=slL-4.5,cuff=6.2,cuffw=q(20,17.2),neck='collar',nh=3.4,nk=1.0,split=True,zipto=1,collar=5.6,cg=.17)
    if kind=='camp':return t({0:'crepe',3:'poplin',4:'poplin'},W=q(31,27.5),L=q(71,61),sh=q(26.5,22.4),Ad=q(26.5,23.4),nw=9.2,nf=q(12,11),nb=2,sw=q(45,38.5),cw=q(43,36.5),sl=q(23,19),neck='collar',nh=2.2,nk=1.0,split=True,zipto=1,collar=7.2)
    if kind=='polo':return t({0:'heavy',2:'rib',3:'rib',4:'rib'},W=q(28.4,24.8),L=q(70,60),Ad=q(25.5,22.4),nw=8.8,nf=q(8.6,8.2),sw=q(39,33),cw=q(37,31),sl=q(21,16),cuff=2.4,cuffw=q(33,27.5),neck='collar',nh=2.8,nk=.98,split=True,zipto=1,collar=5.2,cg=.15)
    if kind=='tank':return t({0:'gym',3:'rib'},W=q(28,24),L=q(72,62),sh=q(17.6,15.2),slope=q(3.4,3.2),nf=q(12.5,12),nb=q(5,5),arm_in=0,sleeve=False,nh=1.4,nk=.95)
    if kind=='blouse':return t({0:'crepe',2:'poplin',3:'poplin'},W=q(29,26),L=q(70,60),sh=q(24,20),Ad=q(26,23.4),nf=q(8,7.6),nh=2.6,nk=.98,neck='stand',sw=q(48,43),cw=q(42,38),sl=slL-3,cuff=4.5,cuffw=q(18.5,16.2),capk=1.16)
    if kind=='kurta':return t({0:'poplin',3:'canvas'},W=q(29.6,26),Wh=q(33,30),L=q(104,98),slit=q(26,26),sh=q(25,21),Ad=q(27,23.8),nf=q(8,7.6),nw=8.8,neck='stand',nh=3.2,nk=.97,sw=q(42,36),cw=q(31,27),sl=slL+2)
    if kind=='kdress':return t({0:'knit',2:'rib',3:'rib'},{'offs':over(.0045,.002)},W=q(28,23.6),wa=q(25.4,19.8),hips=q(27.6,25.2),Wh=q(29,26.5),wy_=q(44,39),hy_=q(60,55),L=q(108,102),sw=q(38,32),cw=q(24,20.5),sl=slL-4,cuff=6,cuffw=q(16.8,14.8),neck='high',nf=q(6.4,6),nb=1.8,nw=q(8.8,8.2),nh=4.5,nk=.96)
    if kind=='adress':return t({0:'crepe',3:'poplin',5:'flow'},{'offs':over(.0035,.003)},W=q(27.6,23.6),wa=None,Wh=q(26,19.0),L=q(45,38.6),sw=q(38,31),cw=q(36,29),sl=q(20,14),nf=q(9.5,10),nh=1.2,nk=.97,skirt_=(q(60,60),q(50,62)))
    if kind=='maxi':return t({0:'flow',2:'poplin',3:'poplin'},{'offs':over(.0045,.006)},W=q(30,26.5),wa=q(31,27.5),hips=q(34,31.5),Wh=q(46,44),wy_=q(44,39),hy_=q(62,57),L=q(132,124),sh=q(25.4,21.2),Ad=q(27,24),sw=q(43,37.5),cw=q(36,32),sl=slL+1,cuff=2.5,cuffw=q(25,22),neck='stand',nf=q(7.2,6.8),nh=2.6,nk=.97)
    CR=q(1.03-.800,1.055-.795)*100 # from the waist to where the legs part
    P=lambda m,opt=None,ease=1.5,**k:(gar.pants(B,h=h,**dict(k,rise=CR+ease,inseam=k['inseam'])),mats(m),dict({'offs':shoe(.0035),'time_':(2.8,1.6,1.1),'damp':.9975},**(opt or {})));D={0:'denim',2:'stiff',3:'rib'}
    if kind=='jeans':return P(D,waist=q(42.5,35.5),hips=q(51,49.5),thigh=q(31.5,30.5),knee=q(23.5,22),hemw=q(21,20),inseam=q(77,76.5))
    if kind=='wide':return P(D,waist=q(43,36),hips=q(54,52),thigh=q(37,36),knee=q(31,31),hemw=q(28,28.5),inseam=q(76.5,76),ease=3.2)
    if kind=='cargo':return P({0:'canvas',2:'stiff'},waist=q(43,36),hips=q(54,52),thigh=q(36,35),knee=q(28,27),hemw=q(23.5,23),inseam=q(75.5,75),ease=3.2)
    if kind=='jogger':return P({0:'fleece',2:'rib',3:'rib'},waist=q(42,35),hips=q(53,51),thigh=q(34,33),knee=q(26,25),hemw=q(21,20),inseam=q(69,68.5),cuff=6,cuffw=q(13.5,12.5),ease=3.2)
    if kind=='chino':return P({0:'wool',2:'stiff'},waist=q(42.5,35.5),hips=q(51.5,50),thigh=q(32,31),knee=q(23,22),hemw=q(19.5,18.5),inseam=q(75,74.5))
    if kind=='leggings':return P({0:'gym',2:'gym'},{'offs':lambda G:np.full(G.n,.0022)},waist=q(41,34),hips=q(46,45),thigh=q(27,26.5),knee=q(18.6,17.6),hemw=q(13.5,12.5),inseam=q(72,71.5))
    if kind=='shorts':return P(D,waist=q(43,36),hips=q(53,51),thigh=q(34,33),knee=q(31,31),hemw=q(31,31),inseam=q(18,12))
    if kind=='bshorts':return P({0:'gym',2:'rib'},waist=q(42,35),hips=q(56,54),thigh=q(39,37),knee=q(36,35),hemw=q(36,35),inseam=q(25,22),ease=3.6)
    K=lambda m,**k:(gar.cskirt(B,h=h,**k),mats(m),{'off':.004,'time_':(2.8,1.6,1.1),'damp':.9975})
    if kind=='mini':return K({0:'canvas',2:'stiff'},waist=q(43,36),L=q(46,42),th=q(28,34),rr=.02)
    if kind=='midi':return K({0:'flow',2:'poplin'},waist=q(42.5,35.5),L=q(76,74),th=q(86,96),rip=8)
    raise KeyError(kind)
