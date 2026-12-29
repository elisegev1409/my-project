# the places people stand in. python3 scenes.py <name> <size> <samples> [env] [led]
from kit import *
LED=[[],[]]
def led(o,side):LED[side].append(o);return o
def ledm(k=0):return mat('led'+str(k),'#ffffff',.4,emit=.0)
W=lambda:mat('white','#f4f1ea',.55,bump=(60,.05))
def stripes(x,y0,y1,side,r=.018,z=.012):led(box((.05,y1-y0,.02),ledm(side),(x,(y0+y1)/2,z)),side)
RB=['#ff4d6d','#ff8a3d','#ffd23f','#5fd068','#23c4c9','#3d8bff','#8a5cff','#ff5fc4']

def garden():
    reset(11);sky(50,112,.10,.6,sunpow=1.15,sunsize=.6);w=W()
    fl=mat('floor','#e9e2d6',.22,coat=.3,tex=tiles(1.1,'#ded5c6','#c9c0b0',.008),bump=(9,.03));box((3.1,60,.3),fl,(0,24,-.15))
    box((60,80,.3),mat('ground','#6f7f4c',.95,tex=noisecol(1.2,'#4a6a35',.8)),(0,24,-.24))
    wt=mat('canal','#3aa6a0',.04,spec=.8,bump=(5,.08));[box((.5,60,.2),wt,(s*1.85,24,-.14)) for s in(-1,1)];[box((.09,60,.12),w,(s*q,24,.0)) for s in(-1,1) for q in(1.57,2.14)]
    WD,HT=10.5,7.6;n=11;ys=[1.2+i*3 for i in range(n)]
    for y in ys:arch(WD,HT,y,.075,w)
    def pt(a,y):hw=WD/2;leg=HT-hw;t=a*(2*leg+math.pi*hw);
    def vault(u,y):
        hw=WD/2;leg=HT-hw;L=2*leg+math.pi*hw;s=u*L
        if s<leg:return(-hw,y,s)
        if s>leg+math.pi*hw:return(hw,y,L-s)
        a=math.pi*(1-(s-leg)/(math.pi*hw));return(math.cos(a)*hw,y,leg+math.sin(a)*hw)
    nb=12
    for k in range(nb+1):tube([vault(k/nb,y) for y in(ys[0],ys[-1])],.03,w)
    clear=glass('clear','#f4fbff',.35)
    for i in range(n-1):
        for k in range(nb):
            c=glass('g%d'%((k+i)%8),RB[(k+i)%8],.80) if rnd.random()<.42 and k>1 else clear;sheet(lambda u,v:vault((k+.04+u*.92)/nb,ys[i]+.08+v*2.84),3,1,c)
    for s in(-1,1):
        for i in range(34):
            y=R(-.5,27);x=s*(2.35+R(0,1)*2.5);kd=rnd.choice(['fern','broad','bush','fern','broad','grass']);plant(kd,(x,y,-.05),R(.7,1.25)*(1.15 if x*s>3.4 else .8))
        for i in range(7):plant('palm',(s*R(3.3,4.5),2.5+i*3.4+R(-.6,.6),R(.8,1.9)),R(.9,1.25))
        for i in range(16):flowers((s*R(2.3,2.9),R(-1,18),0),rnd.choice(['#ff6fa8','#ffb03b','#b98cff','#ff5d4a','#ffffff']),R(.9,1.3))
        for i in range(9):plant('vine',(s*R(1.9,4.2),ys[rnd.randrange(1,8)],R(5.0,6.6)),1.25)
        stripes(s*1.50,-6,40,0 if s<0 else 1)
    # a white shell at the end with a round door
    for k in range(5):a=arch(5.2-k*.7,4.4-k*.5,33+k*.5,.13,w)
    for i in range(14):tree((R(-16,16),R(37,60),0),R(4,7),R(2,3.2))
    return dict(exp=-.15,fstop=.8,rf=.26,rl=2.0)

def hall():
    reset(21);sky(38,-68,.13,.5,sunpow=1.25,sunsize=.7);w=mat('wall','#f6f2ec',.62)
    fl=mat('floor','#efeae2',.13,coat=.5,tex=noisecol(38,'#d9cfc3',.35,8));box((14,70,.3),fl,(1.2,26,-.15))
    n=26
    for i in range(n):
        y=-1.6+i*1.28;c=RB[i%8];o=box((.045,1.02,5.0),glass('fin%d'%(i%8),c,.72),(-2.75-.0*i,y,2.5),(0,0,math.radians(-26)));box((.09,.09,5.2),w,(-2.75,y+.62,2.6))
    box((.5,70,.35),w,(-2.75,26,5.25));box((.6,70,.10),w,(-2.75,26,.05))
    # curved wall on the right with soft niches
    def wall(u,v):
        a=v*math.pi*.5;r=2.6;h=5.4;z=v*(h-r)*1.0 if v<.6 else 0;return(0,0,0)
    prof=[(3.3,0),(3.3,3.2)]+[(3.3-1.9*(1-math.cos(a)),3.2+2.1*math.sin(a)) for a in[i/12*math.pi/2 for i in range(1,13)]]+[(.2,5.35)]
    sheet(lambda u,v:(lambda q,f:(prof[q][0]*(1-f)+prof[min(q+1,len(prof)-1)][0]*f,-6+u*62,prof[q][1]*(1-f)+prof[min(q+1,len(prof)-1)][1]*f))(int(v*(len(prof)-1)),v*(len(prof)-1)-int(v*(len(prof)-1))),24,14,w,.12)
    for i in range(9):
        y=2.2+i*3.4;box((.34,1.2,.42),w,(3.08,y,.21),bev=.06);plant(rnd.choice(['fern','broad']),(3.02,y,.4),.72)
    for i in range(12):box((3.2,.16,.22),w,(-1.2,.2+i*2.6,5.35))
    # moon gate
    y=36;ring=[(math.cos(TAU*i/72)*2.35+.3,y,2.35+math.sin(TAU*i/72)*2.35) for i in range(72)];led(tube(ring,.075,ledm(0),True),0)
    for i in range(20):tree((R(-14,14),R(42,70),0),R(4,8),R(2.2,3.4))
    for i in range(18):plant('bush',(R(-7,8),R(38,42),0),R(1.6,2.8))
    for i in range(10):flowers((R(-3.4,4),R(37,39),0),rnd.choice(['#ff6fa8','#ffb03b','#b98cff']),2)
    box((60,40,.2),mat('lawn','#6fa24a',.9),(0,57,-.13));led(box((.05,60,.03),ledm(1),(2.9,24,.02)),1);led(box((.05,60,.03),ledm(0),(-2.3,24,.02)),0)
    return dict(exp=.05,fstop=.7,rf=.34,rl=1.7)

def bld(x,y,wd,dp,h,col,face,floors=None):
    # a rounded building with arched windows, a shop below and plants on the balconies
    m=mat('b'+col,col,.75,bump=(30,.06));box((dp,wd,h),m,(x+face*dp/2,y,h/2),bev=.32,seg=4);n=max(2,int(wd/1.25));fl=floors or int((h-3.2)/2.6);wn=mat('win','#a9d3e6',.06,metal=.55);fr=mat('frame','#fbf7ef',.5);wrm=mat('shopin','#ffd9a3',.5,emit=1.1)
    for f in range(fl):
        z=3.5+f*2.6
        for i in range(n):
            yy=y-wd/2+(i+.5)*wd/n;w2=wd/n*.52
            box((.10,w2,1.35),wn,(x-face*.01,yy,z+.75));cyl(w2/2,.10,wn,(x-face*.01,yy,z+1.42),(0,math.pi/2,0),32);tube([(x-face*.05,yy-w2/2,z+.08),(x-face*.05,yy-w2/2,z+1.42)]+[(x-face*.05,yy-math.cos(a)*w2/2,z+1.42+math.sin(a)*w2/2) for a in[k/10*math.pi for k in range(11)]]+[(x-face*.05,yy+w2/2,z+.08)],.03,fr,True)
            if rnd.random()<.45:box((.42,w2*1.4,.09),fr,(x-face*.2,yy,z+.02),bev=.03);plant('grass',(x-face*.28,yy-w2*.3,z+.06),.9);flowers((x-face*.28,yy+w2*.2,z+.0),rnd.choice(['#ff5d8f','#ffb03b','#ffffff','#a77bff']),.75)
    k=max(1,int(wd/2.4))
    for i in range(k):
        yy=y-wd/2+(i+.5)*wd/k;w2=wd/k*.8;box((.12,w2,2.2),wrm if rnd.random()<.6 else wn,(x-face*.01,yy,1.3));c=rnd.choice(RB);sheet(lambda u,v:(x-face*(.05+v*1.05),yy-w2*.56+u*w2*1.12,2.85-v*.52+.05*math.sin(u*math.pi*w2*3.2)*v),30,4,mat('aw'+c,c,.8,sheen=.3))
        for g in range(3):garment(rnd.choice(['coat','dress','shirt']),(x-face*.20,yy+(g-1)*w2*.27,1.95),rnd.choice(CLO),math.pi/2,1.0)
def street():
    reset(31);sky(52,150,.12,.62,sunpow=1.);fl=mat('floor','#e8dccb',.5,tex=tiles(.62,'#dccfbd','#c9bba8',.012),bump=(14,.05));box((40,120,.3),fl,(0,50,-.15))
    cs=['#ffd2c2','#fff0cf','#cfe8f4','#ffc9d6','#d9ecd0','#ffe1b8','#e3d6f7','#bfe7de']
    for s in(-1,1):
        y=1.6
        for i in range(9):wd=R(4.2,6.4);bld(s*3.7,y+wd/2,wd,5,R(7.5,12.5),cs[(i*3+(s>0)*2)%8],s);y+=wd+.12
        for i in range(8):tree((s*2.55,4.5+i*5.2+R(-.5,.5),0),R(2.5,3.0),R(.8,1.05));pot((s*2.55,4.5+i*5.2,0),.36,.4,mat('pot','#f3ede2',.6))
        for i in range(7):
            y=2+i*5.2;tube([(s*2.2,y,0),(s*2.2,y,3.1)],.022,mat('pole','#fbf7ef',.35,.2));led(ball(.13,mat('lamp','#fff3dc',.4,emit=1.6),(s*2.2,y,3.2)),0 if s<0 else 1)
    # colored sails over the street: the sun shines through them
    for i in range(16):
        y=2.8+i*2.6;c=RB[(i*3)%8];x0=R(-.5,.3);z=5.4+R(-.25,.5)
        sheet(lambda u,v:(-3.5+7*u,y+(v-.5)*1.55*(1-.35*abs(u-.5)*2),z-.55*math.sin(u*math.pi)+.05*math.sin(v*9+u*6)),24,6,leafmat('sail%d'%((i*3)%8),c,None,.62))
    for i in range(12):h=R(26,60);x=R(-30,30);yy=R(75,130);cyl(R(3,6),h,mat('tower','#f3f0ea',.35),(x,yy,h/2));[box((13,13,.5),mat('green','#7fae5a',.9),(x,yy,z)) for z in np.arange(6,h,7)]
    return dict(exp=-.15,fstop=.6,rf=.05,rl=3.)

def city(y0,y1,n,xs,hs,z=-60,warm=0):
    ms=[mat('tw%d'%i,c,.28,spec=.8) for i,c in enumerate(['#f6f1e8','#dfeaf2','#f3dccb','#cfe3df','#efe6f6'])];gw=mat('tglass','#8fc3dc',.06,metal=.6);gr=mat('tgreen','#6da050',.95)
    for i in range(n):
        x,y=R(*xs),R(y0,y1);h=R(*hs)*(1.3-abs(x)/max(abs(xs[0]),1)*.6);r=R(5,12);m=rnd.choice(ms);t=rnd.random()
        if t<.45:cyl(r,h,gw,(x,y,z+h/2),seg=40);[cyl(r*1.12,.9,m,(x,y,z+q),seg=40) for q in np.arange(3,h,4.4)];cyl(r*.9,1.4,gr,(x,y,z+h+.6),seg=32)
        elif t<.8:
            a=R(-.5,.5);box((r*1.7,r*1.7,h),gw,(x,y,z+h/2),(0,0,a),bev=2.2);[box((r*1.86,r*1.86,.9),m,(x,y,z+q),(0,0,a),bev=.0) for q in np.arange(3,h,4.4)]
        else:cyl(r*1.25,h,m,(x,y,z+h/2),r2=r*.45,seg=48);cyl(r*.3,h*.25,m,(x,y,z+h*1.1),r2=.2)
def terrace():
    reset(41);sky(17,-62,.15,.8,'#ffd9c2',2.2,1.5,glow=('#ffc08a','#ffb3b8','#8fb4ff',1.15));w=W();dk=mat('deck','#c99a6b',.45,tex=planks(.16,'#b98556','#8f5f38'),bump=(20,.04));o=box((30,16,.3),dk,(0,2.2,-.15))
    gl=glass('rail','#e9fbff',.15)
    for i in range(12):box((2.3,.03,1.05),gl,(-13+i*2.4,9.6,.62));box((.05,.06,1.15),mat('gold','#e2b45f',.22,1),(-14.2+i*2.4,9.6,.57))
    box((30,.09,.06),mat('gold','#e2b45f',.22,1),(0,9.6,1.17))
    for s in(-1,1):
        for q,(y,l) in enumerate(((1.6,3.6),(6.6,4.4))):
            x=s*(3.1+q*.4);box((1.05,l,.55),w,(x,y,.27),bev=.12)
            for i in range(9):plant(rnd.choice(['grass','bush','grass','fern']),(x+R(-.35,.35),y+R(-.45,.45)*l,.5),R(.75,1.2))
            for i in range(8):flowers((x+R(-.4,.4),y+R(-.46,.46)*l,.42),rnd.choice(['#ff7a59','#ffb03b','#ff5d8f','#fff1d6']),R(.9,1.3))
    tree((-3.9,5.0,.4),2.7,1.35);tree((4.6,7.6,.4),3.0,1.5)
    so=mat('sofa','#ffb8a1',.9,sheen=.6);box((2.3,.95,.42),so,(3.0,4.1,.3),(0,0,.15),bev=.17);box((2.3,.34,.55),so,(3.06,4.5,.6),(0,0,.15),bev=.15);ball(.24,mat('cush','#23b5b0',.9,sheen=.5),(2.5,4.2,.68),sc=(1,.6,1));ball(.24,mat('cush2','#ffd166',.9,sheen=.5),(3.4,4.3,.68),sc=(1,.6,1))
    for i in range(9):
        x=-6+i*1.5;led(ball(.10,mat('bulb','#ffd9a0',.4,emit=5),(x,3.4+abs(math.sin(i))*0,3.75-.45*math.sin((i%5)/4*math.pi))),i%2)
    tube([(-6+i*.25,3.4,3.86-.45*abs(math.sin(((i/6)%5)/4*math.pi))) for i in range(49)],.007,mat('wire','#5b4a3a',.6))
    box((900,900,1),mat('sea','#7fb2bd',.12,spec=.8),(0,560,-61));city(60,330,95,(-170,170),(28,78))
    return dict(exp=.1,fstop=.5,rf=.05,rl=3.)

def ocean():
    reset(51);sky(44,-140,.12,.62,sunpow=1.1);dk=mat('deck','#e3c49a',.5,tex=planks(.17,'#d6b184','#a87d4f'),bump=(20,.05));box((8.4,12,.25),dk,(0,1.6,-.125))
    # sand, shallow water, deep water
    m=bpy.data.materials.new('water');m.use_nodes=True;t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sp.inputs[0]);cr=N('ShaderNodeValToRGB');r=N('ShaderNodeMapRange');r.inputs[1].default_value=6;r.inputs[2].default_value=120;L(sp.outputs[1],r.inputs[0]);L(r.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(*lin('#8fe9d8'),1);e[1].color=(*lin('#1277a8'),1);q=e.new(.12);q.color=(*lin('#35cfc9'),1);q=e.new(.4);q.color=(*lin('#1fa6c6'),1);L(cr.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.07;n=N('ShaderNodeTexNoise');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,1.5,1);L(g.outputs['Position'],mp.inputs[0]);n.inputs['Scale'].default_value=1.3;n.inputs['Detail'].default_value=7;L(mp.outputs[0],n.inputs['Vector']);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.22;L(n.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    box((900,900,.1),m,(0,450,-.42));sd=mat('sand','#f4e3c3',.95,bump=(26,.25));sheet(lambda u,v:(-40+80*u,-10+v*19+1.0*math.sin(u*9),-.30-.16*v*v),60,20,sd)
    for i,(x,c,y) in enumerate(((-2.7,'#ff6b6b',2.6),(2.9,'#ffc33b',3.8),(-3.2,'#25c2b7',6.4),(3.4,'#8a5cff',7.2))):
        s=1 if x>0 else -1;tube([(x,y,0),(x+s*.12,y,4.0)],.05,mat('mast','#fffaf0',.4));sheet(lambda u,v:(x+s*.1-s*(u*(2.0-1.2*v)),y+.35*math.sin(u*math.pi)*(1-v*.5)+u*.2,3.95-v*2.5*(1-u*.62)-u*.35),18,14,leafmat('sail%d'%i,c,None,.55))
    for i in range(7):s=-1 if i%2 else 1;x=s*R(4.6,8);y=R(3,9);tube([(x,y,-.4),(x-s*.3,y+.1,1.7),(x-s*.75,y+.15,3.4+i*.15)],.10,mat('trunk','#a98660',.85,bump=(25,.6)));plant('palm',(x-s*.75,y+.15,3.4+i*.15),1.35)
    for i in range(12):plant('grass',(rnd.choice([-1,1])*R(4.4,6),R(-1,7),-.33),1.4)
    for i,(x,y) in enumerate(((-9,34),(11,46),(-20,60),(4,80))):cyl(2.6,.7,W(),(x,y,-.1),r2=3.0);ball(2.5,mat('dome','#fffaf2',.35),(x,y,.4),sc=(1,1,.72));
    for s in(-1,1):led(box((.022,11,.02),ledm(0 if s<0 else 1),(s*2.1,1.6,.004)),0 if s<0 else 1)
    for i in range(9):x=R(-60,60);sheet(lambda u,v:(x+(u-.3)*4*(1-v),R(0,0)+70+i*6,v*8),4,8,mat('boat%d'%i,rnd.choice(RB),.8))
    return dict(exp=-.05,fstop=.6,rf=.06,rl=3.)

def pitch():
    reset(61);sky(50,140,.12,.6,sunpow=1.05);g1='#5fa83a';box((90,120,.2),mat('grass','#5fa83a',.9,tex=lambda t,b,g,c:stripeT(t,b,g)),(0,45,-.1))
    ln=mat('line','#ffffff',.8);box((60,.11,.004),ln,(0,1.5,.002));ring=[(math.cos(TAU*i/90)*5.2,1.5+math.sin(TAU*i/90)*5.2,.0) for i in range(91)];sheet(lambda u,v:((5.15+v*.11)*math.cos(TAU*u),1.5+(5.15+v*.11)*math.sin(TAU*u),.003),90,1,ln);[box((.11,90,.004),ln,(s*20,45,.002)) for s in(-1,1)]
    
    seat=[mat('seat%d'%i,c,.45) for i,c in enumerate(['#ff4d6d','#ff8a3d','#ffd23f','#23c4c9','#3d8bff','#8a5cff'])];sm=box((.62,.4,.62),seat[0],(0,0,-99),bev=.08).data;cc=W()
    nr=20
    for r in range(nr):
        rad=24+r*.92;z=.9+r*.66;m=int(rad*3.4)
        sheet(lambda u,v:(math.cos(math.pi*(1-u))*(rad+v*.92)*1.12,22+math.sin(math.pi*u)*(rad+v*.92),z-.3),80,1,cc)
        for i in range(m):
            a=math.pi*(i+.5)/m
            if i%22==0:continue
            o=bpy.data.objects.new('s',sm);o.material_slots[0].link='OBJECT';o.material_slots[0].material=seat[int((i/m*6+r*.12+R(-.25,.25)))%6];link(o,(-math.cos(a)*(rad+.4)*1.12,22+math.sin(a)*(rad+.4),z+.05),(0,0,-a+math.pi/2))
    for k,(rd,z,t) in enumerate(((44,16.5,.5),(31,18.5,.28))):tube([(math.cos(math.pi*i/60)*rd*1.12,22+math.sin(math.pi*i/60)*rd,z) for i in range(61)],t,cc)
    for i in range(31):a=math.pi*i/30;tube([(math.cos(a)*44*1.12,22+math.sin(a)*44,16.5),(math.cos(a)*31*1.12,22+math.sin(a)*31,18.5)],.12,cc)
    sheet(lambda u,v:(math.cos(math.pi*u)*(44-v*13)*1.12,22+math.sin(math.pi*u)*(44-v*13),16.6+v*2),60,3,leafmat('roof','#fdf6ea',None,.6))
    for s in(0,1):led(sheet(lambda u,v:(math.cos(math.pi*(s*.5+u*.5))*30.7*1.12,22+math.sin(math.pi*(s*.5+u*.5))*30.7,17.4+v*.9),40,1,ledm(1-s)),1-s)
    for s in(-1,1):tube([(s*3.66,30,0),(s*3.66,30,2.44)],.06,ln)
    tube([(-3.66,30,2.44),(3.66,30,2.44)],.06,ln)
    return dict(exp=0,fstop=.6,rf=0,rl=3.)
def stripeT(t,b,g):
    N=t.nodes.new;L=t.links.new;sp=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sp.inputs[0]);w=N('ShaderNodeMath');w.operation='SINE';k=N('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=.9;L(sp.outputs[1],k.inputs[0]);L(k.outputs[0],w.inputs[0]);r=N('ShaderNodeMapRange');r.inputs[1].default_value=-.1;r.inputs[2].default_value=.1;L(w.outputs[0],r.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=60;L(g.outputs['Position'],n.inputs['Vector']);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(r.outputs[0],mx.inputs['Factor']);mx.inputs[6].default_value=(*lin('#4f9a30'),1);mx.inputs[7].default_value=(*lin('#76b944'),1);m2=N('ShaderNodeMix');m2.data_type='RGBA';m2.blend_type='MULTIPLY';m2.inputs['Factor'].default_value=.6;L(mx.outputs[2],m2.inputs[6]);L(n.outputs[0],m2.inputs[7]);L(m2.outputs[2],b.inputs['Base Color'])

def night():
    reset(71);plainworld('#6d5aa8','#1f2f6b',.42);fl=mat('floor','#4b4257',.16,tex=tiles(.7,'#3f3850','#2f2a3d',.012),coat=.6,bump=(10,.12));box((40,120,.3),fl,(0,50,-.15))
    cs=['#8a6a9c','#b0766a','#5d78a8','#a8685f','#5b8a86','#9a6f4f']
    for s in(-1,1):
        y=2.0
        for i in range(8):wd=R(4.2,6);bld(s*3.9,y+wd/2,wd,4,R(6.5,10),cs[(i*2+(s>0))%6],s);y+=wd+.1
        for i in range(7):y=3.2+i*4.4;tree((s*2.9,y,0),2.5,.85)
        for i in range(10):
            y=2+i*3.0;c=rnd.choice(['#ff5da2','#ffb03b','#35d6c8','#8f7bff','#ff6b4a']);k=rnd.randrange(3);zz=R(2.9,5.6);mm=mat('sign'+c,c,.4,emit=3.2);
            if k==0:tube([(s*3.45,y+math.cos(TAU*j/28)*.42,zz+math.sin(TAU*j/28)*.42) for j in range(28)],.045,mm,True)
            elif k==1:[box((.05,.75-.18*q,.07),mm,(s*3.45,y,zz+q*.2),bev=.02) for q in range(3)]
            else:box((.06,.32,1.1),mm,(s*3.45,y,zz),bev=.03)
    wm=['#ffd08a','#ffb15c','#ff8f6b','#ffd9a8','#ff9fc4','#9fd8ff']
    for i in range(15):
        y=1.8+i*2.35
        for j in range(9):
            t=j/8;x=-3.5+7*t;z=4.9-.75*math.sin(t*math.pi)+R(-.06,.06);c=rnd.choice(wm);o=ball(R(.10,.17),mat('lan'+c,c,.5,emit=6.5),(x,y,z-.16),20,(1,1,1.15));
        tube([(-3.5+7*k/20,y,4.92-.75*math.sin(k/20*math.pi)) for k in range(21)],.006,mat('wire','#2a2233',.6))
    for s in(-1,1):led(box((.05,46,.03),ledm((s+1)//2),(s*1.9,18,.015)),(s+1)//2)
    area((1.8,-3.2,3.1),(0,0,1.1),1.6,1.6,'#ffd9b0',60);area((-2.4,-2.6,1.8),(0,0,1.1),1.2,2.,'#9db8ff',26)
    bpy.context.scene['keyd']=[.48,-.72,.50];bpy.context.scene['keyc']=[1.5,1.2,.92]
    return dict(exp=.9,fstop=.42,rf=.42,rl=1.6)

def runway():
    reset(81);plainworld('#ffe9dc','#fff7f0',.55);fl=mat('floor','#f7efe7',.10,coat=.7);box((2.9,60,.14),fl,(0,24,-.07));box((30,80,.2),mat('side','#e7d6c8',.8),(0,24,-.25))
    grad=['#ff5d73','#ff7f50','#ffb03b','#ffe08a','#ffc2d9','#c79bff','#7f9bff','#5fd0c4']
    for s in(-1,1):
        for i in range(150):
            y=-1.6+i*.21+R(-.1,.1);x=s*(1.72+R(0,1)**.8*1.9);h=max(0,(abs(x)-1.7)*.62);c=grad[min(7,int((y+2)/30*8+R(-.6,.6)))%8] if y>-2 else grad[0]
            flowers((x,y,h-.12),c,R(1.0,1.5))
        for i in range(60):plant(rnd.choice(['bush','fern','bush']),(s*R(2.2,4.4),R(-1.5,30),R(.0,1.3)),R(.7,1.1))
        for i in range(26):plant('vine',(s*R(2.9,3.7),R(0,30),R(3.9,4.9)),1.3)
        led(box((.06,60,.05),ledm((s+1)//2),(s*1.40,24,.012)),(s+1)//2)
        sheet(lambda u,v:(s*(4.4-.9*v*v),-3+u*40,v*5.6),20,10,mat('drape','#fff1e8',.9,sheen=.4))
    for i in range(11):y=2+i*3;a=arch(7.4,5.4,y,.05,mat('gold','#e2b45f',.22,1));[flowers((math.cos(t)*3.7,y,1.7+math.sin(t)*3.7),rnd.choice(grad),1.2) for t in[math.pi*k/9 for k in range(1,9)]]
    for i in range(9):y=-1+i*3.4;spot((2.4,y-1.6,5.3),(0,y,0),'#fff0dc',150,44);spot((-2.4,y-1.6,5.3),(0,y,0),'#ffe6e0',110,44)
    box((9,.2,7),mat('end','#fff6ec',.6,emit=1.3),(0,37,3.3));bpy.context.scene['keyd']=[.42,-.62,.66];bpy.context.scene['keyc']=[2.2,2.0,1.75]
    return dict(exp=.75,fstop=.6,rf=.42,rl=1.5)

def arena():
    reset(91);sky(58,175,.12,.5,sunpow=.9);w=W();fl=mat('floor','#f3ece3',.12,coat=.6,tex=noisecol(30,'#e2d6c8',.35,8));cyl(5.2,.34,fl,(0,1.6,-.17),seg=128);cyl(6.0,.24,w,(0,1.6,-.24),seg=128);box((120,120,.2),mat('out','#d9e4d2',.9),(0,40,-.36))
    n=26
    for i in range(n):
        a=math.pi*(.06+.88*i/(n-1));s=0 if a>math.pi/2 else 1;r=7.0;x=math.cos(a)*r;y=2.0+math.sin(a)*r;h=3.2+3.4*math.sin(a)**2+(.35 if i%2 else 0);rz=a+math.pi/2;c=RB[int(i/n*8)]
        sheet(lambda u,v:(x+math.cos(rz)*(u-.5)*.66*(1-.25*v)+math.cos(a)*v*v*1.5,y+math.sin(rz)*(u-.5)*.66*(1-.25*v)+math.sin(a)*v*v*1.5,v*h),4,14,glass('fin%d'%int(i/n*8),c,.75),.05)
        led(tube([(x+math.cos(rz)*.36*(1-.25*v)+math.cos(a)*v*v*1.5,y+math.sin(rz)*.36*(1-.25*v)+math.sin(a)*v*v*1.5,v*h) for v in[k/12 for k in range(13)]],.030,ledm(s)),s)
    led(sheet(lambda u,v:((4.9+v*.09)*math.cos(math.pi*(.5+u)),1.6+(4.9+v*.09)*math.sin(math.pi*(.5+u)),.008),60,1,ledm(0)),0);led(sheet(lambda u,v:((4.9+v*.09)*math.cos(math.pi*(1.5+u)),1.6+(4.9+v*.09)*math.sin(math.pi*(1.5+u)),.008),60,1,ledm(1)),1)
    led(box((.05,4.6,.02),ledm(0),(-.05,-1.0,.0)),0);led(box((.05,4.6,.02),ledm(1),(.05,-1.0,.0)),1)
    for i in range(20):a=math.pi*R(.02,.98);r=R(12,24);tree((math.cos(a)*r,2+math.sin(a)*r,-.3),R(5,8),R(2.2,3.4))
    for i in range(26):a=math.pi*i/25;plant('bush',(math.cos(a)*8.9,2+math.sin(a)*8.9,-.3),R(1.2,1.9));flowers((math.cos(a+.05)*8.3,2+math.sin(a+.05)*8.3,-.3),rnd.choice(['#ff6fa8','#ffb03b','#ffffff','#a77bff']),1.8)
    city(120,300,30,(-140,140),(25,70),-20)
    return dict(exp=-.1,fstop=.6,rf=.36,rl=1.7)

def closet():
    reset(101);plainworld('#ffe8d2','#fff4e6',.32);wd=mat('wood','#d8aa7a',.42,tex=planks(.42,'#cd9c6b','#a9733f'),bump=(18,.04));fl=mat('floor','#e6cba8',.28,tex=planks(.2,'#dcbd95','#b48a5c'),coat=.25);box((12,24,.2),fl,(0,6,-.1));w=mat('pl','#fbf4ea',.7);rug=mat('rug','#f6c9c0',.98,sheen=.8,bump=(160,.6));cyl(1.25,.03,rug,(0,.1,.015),seg=96)
    gold=mat('gold','#e2b45f',.22,1);warm=mat('warm','#ffd9a8',.5,emit=7)
    for s in(-1,1):
        x=s*2.55;box((.06,20,4.6),wd,(s*3.05,6,2.3));
        for k in range(9):y=-1.6+k*1.55;box((1.0,.05,4.4),wd,(x,y,2.2))
        for z in(.42,2.35,3.6,4.4):box((1.0,14.2,.05),wd,(x,4.6,z))
        for k in range(8):
            y=-1.6+(k+.5)*1.55;tube([(x,y-.74,2.18),(x,y+.74,2.18)],.016,gold);box((.03,1.4,.02),warm,(x-s*.42,y,2.31));box((.03,1.4,.02),warm,(x-s*.42,y,3.56))
            for i in range(9):garment(rnd.choice(['coat','dress','shirt','pants']),(x,y-.62+i*.155,2.08),rnd.choice(CLO),R(-.12,.12),R(.94,1.02))
            for i in range(3):shoe((x-s*.2,y-.45+i*.45,.45),rnd.choice(CLO),s*math.pi/2+math.pi)
            for i in range(3):
                h=R(.2,.34);
                if rnd.random()<.6:box((.42,.34,h),mat('box'+str(rnd.randrange(5)),rnd.choice(CLO),.7),(x,y-.46+i*.45,2.38+h/2),bev=.02)
                else:ball(.17,mat('bag'+str(rnd.randrange(5)),rnd.choice(CLO),.45),(x,y-.46+i*.45,2.55),sc=(.7,1,.9))
    box((12,.1,5),w,(0,12.6,2.5));ring=[(math.cos(TAU*i/80)*1.15,12.4,1.95+math.sin(TAU*i/80)*1.15) for i in range(80)];led(tube(ring,.05,warm,True),0);cyl(1.12,.03,mat('mirror','#e9f2f5',.03,1),(0,12.45,1.95),(math.pi/2,0,0),96)
    box((1.7,.62,.4),mat('bench','#f0a898',.95,sheen=.7),(0,7.6,.3),bev=.13);pot((-1.35,10.9,0),.26,.4,mat('pot','#fffaf0',.4));plant('broad',(-1.35,10.9,.35),.95);pot((1.35,10.9,0),.26,.4,mat('pot','#fffaf0',.4));plant('fern',(1.35,10.9,.35),.8)
    box((8,24,.1),w,(0,6,4.75));[led(box((.07,20,.03),warm,(s*.95,5,4.68)),(s+1)//2) for s in(-1,1)]
    for i in range(4):area((0,-1+i*3.6,4.55),(0,-1+i*3.6,0),1.6,1.6,'#fff0dc',95)
    area((.9,-3.6,2.7),(0,0,1.1),1.5,1.5,'#fff2e2',42);bpy.context.scene['keyd']=[.38,-.68,.62];bpy.context.scene['keyc']=[1.9,1.72,1.5]
    return dict(exp=.2,fstop=.55,rf=.10,rl=2.4)

def studio():
    reset(111);plainworld('#ffd9cf','#cfe4ff',.55);m=mat('cyc','#ffc7b4',.9,bump=(30,.04))
    def cyc(u,v):
        x=-9+18*u;r=2.2;d=5.2
        if v<.45:return(x,-5+(d-r+5)*v/.45,0)
        if v<.65:a=(v-.45)/.2*math.pi/2;return(x,d-r+math.sin(a)*r,r-math.cos(a)*r)
        return(x,d,r+(v-.65)/.35*8)
    sheet(cyc,4,60,m)
    # window light with leaves in front of it
    l=bpy.data.lights.new('sun','SUN');l.energy=3.4;l.angle=.018;l.color=(1,.86,.70);o=bpy.data.objects.new('sun',l);d=Vector((-.72,-.62,.52)).normalized();o.rotation_euler=d.to_track_quat('Z','Y').to_euler();link(o,(0,0,0),o.rotation_euler);bpy.context.scene['sund']=list(d);bpy.context.scene['sunc']=[x*3.4 for x in l.color]
    c=d*7+Vector((.6,3.0,1.9));q=d.to_track_quat('Z','Y');fr=mat('card','#ffffff',.9)
    def P(x,y):return c+q@Vector((x,y,0))
    for a,b,w,h in((-6,0,8.6,14),(6.2,0,8.6,14),(0,8.3,14,12),(0,-7.6,14,12)):v=[P(a-w/2,b-h/2),P(a+w/2,b-h/2),P(a+w/2,b+h/2),P(a-w/2,b+h/2)];o=ob(mesh(v,[(0,1,2,3)]),fr);o.visible_camera=False
    for a,b,w,h in((0,0,.10,5),(0,.7,5,.10),(0,-.8,5,.10)):v=[P(a-w/2,b-h/2),P(a+w/2,b-h/2),P(a+w/2,b+h/2),P(a-w/2,b+h/2)];o=ob(mesh(v,[(0,1,2,3)]),fr);o.visible_camera=False
    for i in range(3):o=plant('palm',P(-1.5+i*1.6,-2.0+R(-.3,.3))+d*.8,.8);o.visible_camera=False
    for s in(-1,1):led(tube([(s*6.2,4.7,.02),(s*6.2,4.9,6)],.03,ledm((s+1)//2)),(s+1)//2)
    return dict(exp=1.1,fstop=0,rf=.10,rl=2.6)
def bedroom(layer=0):
    reset(121);plainworld('#4b4f9a','#28306e',.55);fl=mat('floor','#b98f66',.4,tex=planks(.2,'#a87f58','#7d5a3a'),bump=(18,.05));box((9,9,.2),fl,(0,0,-.1));cyl(1.55,.03,mat('rug','#c9b8f0',.98,sheen=.8,bump=(120,.7)),(0,-1.0,.015),seg=96)
    wd=mat('bedw','#f1e6da',.6);box((1.86,2.25,.34),wd,(0,.02,.2),bev=.10);sh=mat('linen','#f7f1f4',.9,sheen=.5,bump=(9,.25));box((1.72,2.1,.26),sh,(0,.02,.46),bev=.09,seg=6);box((2.0,.16,1.05),mat('head','#8c7bd6',.9,sheen=.7),(0,1.2,.6),bev=.07)
    ball(.36,sh,(0,.80,.655),72,(1.42,.78,.34));ball(.30,mat('pil2','#cfe0ff',.9,sheen=.6),(.02,1.02,.74),64,(1.7,.55,.62))
    if True:
        # the blanket follows the shape of someone lying under it
        cv=mat('duvet','#7fa8ff',.92,sheen=.9,bump=(7,.35),tex=noisecol(2.2,'#c08bff',.8))
        def f(u,v):
            x=(u-.5)*2.06;y=.42-v*1.62;b=.60;body=.17*math.exp(-(x/.24)**2)*(1-.42*v)+.05*math.exp(-((abs(x)-.13)/.09)**2)*max(0,v-.45)+.10*math.exp(-(x/.16)**2)*math.exp(-((v-.93)/.06)**2)
            fold=.028*noise.noise(Vector((x*3.4,y*3.1,3)))+.016*noise.noise(Vector((x*9,y*8,7)));dr=max(0,abs(x)-.88);z=b+.045+body+fold-(dr*2.3);roll=math.exp(-(v/.055)**2)*.035;return(x*(1-.10*(dr>0)),y+.02*noise.noise(Vector((x*5,1,1))),max(.12,z+roll))
        d=sheet(f,90,80,cv,.045);d.name='duvet'
    for s_ in(-1,1):
        cyl(.27,.5,wd,(s_*1.42,.95,.25));led(ball(.13,mat('moonl%d'%s_,'#ffe3bd',.5,emit=5),(s_*1.42,.95,.68)),(s_+1)//2)
    pot((1.72,-.35,0),.2,.32,mat('pot','#f4e7dc',.6));plant('broad',(1.72,-.35,.3),.62);box((.3,.2,.045),mat('book','#ff8f8f',.7),(-1.38,.72,.53),(0,0,.4))
    for s_ in(-1,1):shoe((-.62+s_*.02,-1.28,.03),'#ffb3c7',.2)
    area((-2.6,-1.2,3.2),(0,.1,.5),.9,1.6,'#a9c4ff',95,70);area((2.4,1.8,2.4),(0,.3,.5),.8,.8,'#ffc9a3',30);area((.4,-1.4,3.6),(0,.6,.6),.7,.7,'#dfe6ff',26)
    s=bpy.context.scene;s['keyd']=[-.62,-.30,.74];s['keyc']=[.95,1.10,1.55];return dict(exp=.7,fstop=0,rf=0,rl=3.,cam='bed')
def house(x,y,rot,col,door,k):
    e=Matrix.Translation((x,y,0))@Matrix.Rotation(rot,4,'Z');w=mat('hw','#fbf6ee',.28,coat=.5);c=mat('hc'+col,col,.18,coat=.8,metal=.15);warm=mat('hwarm','#ffd9a0',.5,emit=1.5);G=[]
    def A(o):G.append(o);return o
    def shell(u,v):
        # a smooth pod, open at the front
        a=math.radians(28)+u*math.radians(304);r=1.62*(1-.10*math.sin(v*math.pi))*(math.cos(v*1.25)**.42);h=2.62*math.sin(v*math.pi/2)**.9;return(math.sin(a)*r*1.06,-math.cos(a)*r,h)
    A(sheet(shell,56,20,w,.10));A(sheet(lambda u,v:(lambda p:(p[0]*.93,p[1]*.93,p[2]*.985))(shell(u,v)),40,16,warm))
    A(cyl(1.35,.06,mat('hfl','#ffe9cf',.5),(0,0,.03),seg=64))
    def roof(u,v):a=TAU*u;r=1.72*math.cos(v*math.pi/2)**.8;return(math.sin(a)*r*1.02,-math.cos(a)*r*.98,2.30+1.05*math.sin(v*math.pi/2)-.10*math.cos(a)*(1-v))
    A(sheet(roof,64,16,c,.05))
    A(tube([(math.sin(TAU*j/64)*1.74,-math.cos(TAU*j/64)*1.70,2.28-.10*math.cos(TAU*j/64)) for j in range(64)],.045,mat('gold','#e2b45f',.22,1),True))
    for q in(-1,1):A(sheet(lambda u,v:(q*(.40+.36*u),-1.44+.16*u*u,.06+2.0*v),6,6,glass('hg'+col,col,.55)))
    for j in range(5):A(garment(rnd.choice(['coat','dress','shirt']),(-.34+j*.17,.35,1.72),rnd.choice(CLO),R(-.2,.2),.95))
    A(tube([(-.6,.35,1.80),(.6,.35,1.80)],.015,mat('gold','#e2b45f',.22,1)))
    A(led(tube([(math.sin(math.radians(28+304*j/60))*1.75,-math.cos(math.radians(28+304*j/60))*1.65,.05) for j in range(61)],.022,ledm(k%2)),k%2))
    for o in G:o.matrix_world=e@o.matrix_basis
    for q in(-1,1):
        p=e@Vector((q*1.25,-1.75,0));flowers(p,rnd.choice(['#ff6fa8','#ffb03b','#b98cff','#ffffff']),1.4);plant('bush',e@Vector((q*1.85,-1.15,0)),.85)
def plaza():
    reset(131);sky(46,-140,.12,.6,sunpow=1.05);fl=mat('floor','#efe4d4',.4,tex=tiles(.8,'#e4d6c2','#cdbda7',.012),bump=(12,.05));cyl(13,.2,fl,(0,0,-.1),seg=128);box((140,140,.2),mat('lawn','#77ad4d',.95,tex=noisecol(.9,'#5b9440',.8)),(0,30,-.13))
    H=[(-8.2,3.6,.62,'#ff8fa3','#ff4d6d'),(-4.3,6.0,.3,'#ffc857','#ff9f1c'),(0,7.0,0,'#6fd3c7','#1fa99a'),(4.3,6.0,-.3,'#8fb6ff','#3d6bff'),(8.2,3.6,-.62,'#c3a1ff','#7c4dff')]
    for k,(x,y,r,c,d) in enumerate(H):house(x,y,r,c,d,k)
    w=W();cyl(1.25,.30,w,(0,2.9,.15),seg=96);cyl(1.12,.31,mat('pool','#59d3d0',.05,spec=.8,bump=(6,.2)),(0,2.9,.16),seg=96);cyl(.42,.75,w,(0,2.9,.37),r2=.16);led(ball(.30,mat('orb','#fffaf0',.12,emit=.6),(0,2.9,1.05)),0)
    for rr,k in((2.4,0),(4.6,1)):led(sheet(lambda u,v:((rr+v*.05)*math.cos(TAU*u),.6+(rr+v*.05)*math.sin(TAU*u),.006),120,1,ledm(k)),k)
    for x,y in((-6.2,6.6),(6.2,6.6),(-10.6,5.6),(10.6,5.6),(-2.2,9.6),(2.2,9.6),(-9.8,.6),(9.8,.6)):tree((x,y,0),R(2.6,3.4),R(1.1,1.5))
    for i in range(30):a=math.pi*i/29;x=math.cos(a)*12.4;y=math.sin(a)*12+1;plant(rnd.choice(['bush','grass','bush']),(x,y,0),R(1.2,2));flowers((math.cos(a)*11.7,math.sin(a)*11.2+1,0),rnd.choice(['#ff6fa8','#ffb03b','#ffffff','#a77bff']),1.6)
    for s in(-1,1):box((1.7,.5,.12),mat('ben','#e8b98a',.5),(s*3.3,3.9,.45),(0,0,-s*.5),bev=.04);[cyl(.05,.42,w,(s*3.3+q*.6,3.9-s*q*.3,.21)) for q in(-1,1)]
    for i in range(40):tree((R(-40,40),R(20,60),0),R(5,9),R(2.4,4))
    city(110,280,34,(-160,160),(24,64),-14)
    for j in range(3):
        for i in range(17):
            t=i/16;x=-9+18*t;y=1.4+j*2.6;z=4.6-1.0*math.sin(t*math.pi);c=rnd.choice(RB);sheet(lambda u,v:(x+(u-.5)*.5*(1-v),y+.02*math.sin(u*9),z-v*.42),3,3,leafmat('flag'+c,c,None,.55))
        tube([(-9+18*k/24,1.4+j*2.6,4.6-1.0*math.sin(k/24*math.pi)) for k in range(25)],.008,mat('wire','#7a6a58',.6))
    return dict(exp=-.1,fstop=0,rf=.05,rl=3.,cam='plaza')
PL=dict(bedroom=bedroom,plaza=plaza,garden=garden,hall=hall,street=street,terrace=terrace,ocean=ocean,pitch=pitch,night=night,runway=runway,arena=arena,closet=closet,studio=studio)
CAMS=dict(bed=((0,-1.75,4.35),(0,.02,.5),44,1.),plaza=((0,-10.6,3.7),(0,1.6,1.15),38,1.9))
def go(p):bpy.context.scene.render.filepath=p;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    import time,json
    n,res,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);what=sys.argv[4:] or ['pic'];t=time.time();o=PL[n]();OUT='/home/claude/work/v6/places/'
    s=bpy.context.scene;setup(spp,o['exp'])
    def cams(res):
        k=o.get('cam')
        if not k:return camera(res,o['fstop'])
        c=bpy.data.cameras.new('c');c.sensor_fit='VERTICAL';c.sensor_height=36;ob2=bpy.data.objects.new('c',c);loc,to,fov,asp=CAMS[k];link(ob2,loc,(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler());c.lens=18/math.tan(math.radians(fov)/2);c.clip_end=2000;s.camera=ob2;s.render.resolution_y=res;s.render.resolution_x=int(res*asp)
    if 'pic' in what:cams(res);go(f'{OUT}{n}_{res}.png');print('PIC',n,round(time.time()-t),'s',len(bpy.data.objects),flush=True)
    if 'led' in what:
        # only the colored lights: left ones red, right ones green, everything else dark
        cams(560);s.view_settings.view_transform='Standard';s.view_settings.exposure=0;wd=s.world;s.world=bpy.data.worlds.new('dark');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[1].default_value=0
        for x in bpy.data.objects:
            if x.type=='LIGHT':x.hide_render=True
        for m in bpy.data.materials:
            for q in m.node_tree.nodes:
                if q.type=='BSDF_PRINCIPLED':q.inputs['Emission Strength'].default_value=0
        for i in(0,1):
            m=bpy.data.materials.new('L%d'%i);m.use_nodes=True;b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,0,0,1) if i==0 else (0,1,0,1);b.inputs['Emission Strength'].default_value=6;b.inputs['Base Color'].default_value=(0,0,0,1)
            for x in LED[i]:
                if x.type=='CURVE':x.data=x.data.copy();x.data.materials.clear();x.data.materials.append(m)
                else:x.material_slots[0].link='OBJECT';x.material_slots[0].material=m
        s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_mode='RGB';go(f'{OUT}{n}_led.exr');s.world=wd
    if 'duvet' in what:
        cams(res);s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
        for x in bpy.data.objects:
            if x.type in('MESH','CURVE') and x.name!='duvet':x.is_holdout=False;x.visible_camera=False
        go(f'{OUT}{n}_duvet.png')
    json.dump(dict(o,sund=list(s.get('sund',[])),sunc=list(s.get('sunc',[])),keyd=list(s.get('keyd',[])),keyc=list(s.get('keyc',[]))),open(f'{OUT}{n}.json','w'))
    if 'env' in what:
        reset();LED[0].clear();LED[1].clear();PL[n]();s=bpy.context.scene;setup(48,0);s.cycles.use_denoising=True;s.view_settings.view_transform='Standard'
        for x in bpy.data.objects:
            if x.type=='LIGHT' and x.data.type=='SUN':x.hide_render=False
        c=bpy.data.cameras.new('p');c.type='PANO';c.panorama_type='EQUIRECTANGULAR';ob_=bpy.data.objects.new('p',c);link(ob_,(0,0,1.15),(math.pi/2,0,0));s.camera=ob_;s.render.resolution_x=256;s.render.resolution_y=128;s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_mode='RGB';go(f'{OUT}{n}_env.exr')
    print('DONE',n,round(time.time()-t),'s',flush=True)
