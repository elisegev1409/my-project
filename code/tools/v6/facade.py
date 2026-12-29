# builds real 3D pieces of house fronts in Blender and bakes them: color, normal + shade, glass + paint + depth. 16 kinds, each repeats without a seam
import bpy,sys,math,random,os
OUT='/home/claude/work/v6/tmp/fac/';RES=int(os.environ.get('RES','512'));ONLY=os.environ.get('ONLY','')
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=False;s.render.film_transparent=False;s.view_settings.view_transform='Standard' if False else 'Raw';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16';s.cycles.max_bounces=0;s.cycles.pixel_filter_type='BLACKMAN_HARRIS';s.render.threads_mode='AUTO'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1);return s
def lin(h):
    if isinstance(h,tuple):return h
    h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))
# a material = (color, glass, tint, noise amount). made once per pass
class K:
    def __init__(s,W,H):s.W,s.H=W,H;s.v=[];s.f=[];s.m=[];s.mats=[];s.key={}
    def mat(s,c,g=0,t=0,n=.0,sc=8.):
        k=(lin(c),g,t,n,sc)
        if k not in s.key:s.key[k]=len(s.mats);s.mats.append(k)
        return s.key[k]
    def box(s,x0,x1,y0,y1,z0,z1,m,wrap=True):
        b=len(s.v);s.v+=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
        for q in[(4,5,7,6),(0,2,3,1),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]:s.f.append(tuple(b+i for i in q));s.m.append(m)
    def quad(s,p,m):b=len(s.v);s.v+=p;s.f.append(tuple(range(b,b+len(p))));s.m.append(m)
    def cyl(s,x,y,z,r,h,ax,m,n=14):
        b=len(s.v)
        for e in(0,1):
            for i in range(n):
                a=i/n*2*math.pi;c,d=math.cos(a)*r,math.sin(a)*r;s.v.append((x+c,y+e*h,z+d) if ax=='y' else (x+e*h,y+c,z+d) if ax=='x' else (x+c,y+d,z+e*h))
        for i in range(n):
            j=(i+1)%n;s.f.append((b+i,b+j,b+n+j,b+n+i));s.m.append(m)
        s.f.append(tuple(b+n+i for i in range(n)));s.m.append(m);s.f.append(tuple(b+i for i in reversed(range(n))));s.m.append(m)
    def arch(s,x0,x1,y0,ys,z0,z1,m,n=12):# filled arch shape, extruded
        r=(x1-x0)/2;c=(x0+x1)/2;P=[(x0,y0),(x1,y0)]+[(c+math.cos(a)*r,ys+math.sin(a)*r) for a in[i/n*math.pi for i in range(n+1)]];b=len(s.v)
        s.v+=[(x,y,z1) for x,y in P]+[(x,y,z0) for x,y in P];k=len(P);s.f.append(tuple(range(b,b+k)));s.m.append(m)
        for i in range(k):j=(i+1)%k;s.f.append((b+i,b+j,b+k+j,b+k+i));s.m.append(m)
    def obj(s,x,y,z,kind,m,**o):pass
R=random.Random(3)
def window(k,x,y,w,h,fr,shut=None,cur=None,z=0,div=2,depth=.16,sill=True,room='#2b2f36',box=True):
    # opening with a frame, glass that you can look through, a curtain, and a rolling shutter
    F=k.mat(fr,0,0);k.box(x-.05,x+w+.05,y-.05,y+h+.05,z-.9,z-.88,k.mat(room,1));inn(k,x,y,w,h,z-depth,cur)
    t=.055
    for a in range(div+1):
        q=x+(w-t)*a/div;k.box(q,q+t,y,y+h,z-depth-.05,z-depth+.02,F)
    k.box(x,x+w,y,y+t,z-depth-.05,z-depth+.02,F);k.box(x,x+w,y+h-t,y+h,z-depth-.05,z-depth+.02,F)
    if sill:k.box(x-.08,x+w+.08,y-.07,y,z-depth,z+.07,k.mat('#d9d5cc'))
    if shut:
        c,a=shut;n=int(h*a/.075);S=k.mat(c,0,0)
        for i in range(n):k.box(x,x+w,y+h-(i+1)*.075+.012,y+h-i*.075,z-depth+.03,z-depth+.055,S)
        if n:k.box(x,x+w,y+h-n*.075-.03,y+h-n*.075+.008,z-depth+.025,z-depth+.07,k.mat('#8f9094'))
def inn(k,x,y,w,h,z,cur):
    # what you see in the room
    if cur=='open':
        for a,b in((0,.2),(.8,1)):folds(k,x+w*a,x+w*b,y,y+h,z-.16,'#d9cfc0')
    elif cur=='half':folds(k,x,x+w*.55,y,y+h,z-.16,'#e6dccb')
    elif cur=='full':folds(k,x,x+w,y,y+h,z-.16,'#ece4d6')
    elif cur=='lamp':k.box(x+w*.62,x+w*.86,y+h*.42,y+h*.62,z-.5,z-.3,k.mat('#f3dfb0',1));k.box(x+w*.72,x+w*.75,y,y+h*.42,z-.45,z-.42,k.mat('#6b5a45',1))
    elif cur=='plant':
        for i in range(9):a=i*.7;k.box(x+w*.3+math.cos(a)*.12-.05,x+w*.3+math.cos(a)*.12+.05,y+.15+i*.05,y+.32+i*.06,z-.3+math.sin(a)*.08,z-.27+math.sin(a)*.08,k.mat('#3f6b38',1))
def folds(k,x0,x1,y0,y1,z,c):
    n=max(2,int((x1-x0)/.11));m=k.mat(c,1)
    for i in range(n):
        a=x0+(x1-x0)*i/n;b=x0+(x1-x0)*(i+1)/n;c2=(a+b)/2;k.quad([(a,y0,z),(c2,y0,z+.05),(c2,y1,z+.05),(a,y1,z)],m);k.quad([(c2,y0,z+.05),(b,y0,z),(b,y1,z),(c2,y1,z+.05)],m)
def holes(k,rects,m,z0=-1.,z1=0.,x0=None,x1=None,y0=0,y1=None):
    # a wall with holes: cut into a grid of boxes
    X0=0 if x0 is None else x0;X1=k.W if x1 is None else x1;Y1=k.H if y1 is None else y1
    xs=sorted({X0,X1}|{v for r in rects for v in(r[0],r[1])});ys=sorted({y0,Y1}|{v for r in rects for v in(r[2],r[3])})
    for j in range(len(ys)-1):
        run=None
        for i in range(len(xs)-1):
            cx,cy=(xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2;h=any(r[0]<cx<r[1] and r[2]<cy<r[3] for r in rects)
            if not h:
                if run is None:run=xs[i]
            if (h or i==len(xs)-2) and run is not None:k.box(run,xs[i] if h else xs[i+1],ys[j],ys[j+1],z0,z1,m);run=None
def ac(k,x,y,z=0):
    k.box(x,x+.82,y,y+.56,z+.06,z+.36,k.mat('#d8d9d6'));k.cyl(x+.52,y+.28,z+.355,.21,.012,'z',k.mat('#3a3d41'),20)
    for i in range(5):k.box(x+.31,x+.73,y+.10+i*.085,y+.115+i*.085,z+.37,z+.385,k.mat('#c9cac8'))
    k.box(x+.04,x+.09,y-.06,y,z,z+.34,k.mat('#8b8d8f'));k.box(x+.73,x+.78,y-.06,y,z,z+.34,k.mat('#8b8d8f'));k.cyl(x-.05,y+.1,z+.03,.022,1.1,'y',k.mat('#cfcfca'))
def rail(k,x0,x1,y,z,h=1.0,c='#3b3f45',step=.12,r=.011):
    m=k.mat(c);k.box(x0,x1,y+h-.04,y+h,z-.025,z+.025,m);k.box(x0,x1,y+.07,y+.10,z-.015,z+.015,m);n=max(1,int((x1-x0)/step))
    for i in range(n+1):a=x0+(x1-x0)*i/n;k.box(a-r,a+r,y+.08,y+h-.02,z-r,z+r,m)
def glassrail(k,x0,x1,y,z,h=1.0,step=1.6):
    n=max(1,round((x1-x0)/step))
    for i in range(n):a=x0+(x1-x0)*i/n;b=x0+(x1-x0)*(i+1)/n;k.box(a+.02,b-.02,y+.06,y+h,z-.008,z+.008,k.mat('#a9c0c4',.75))
    k.box(x0,x1,y+h,y+h+.035,z-.025,z+.025,k.mat('#b9bdc0'));k.box(x0,x1,y,y+.07,z-.03,z+.03,k.mat('#a7abae'))
def mannequin(k,x,y,z,c1,c2,s=1):
    b=k.mat('#e9dfd2',1);k.cyl(x,y+1.52*s,z,.085*s,.22*s,'y',b);k.cyl(x,y+1.42*s,z,.045*s,.12*s,'y',b);A=k.mat(c1,1);B=k.mat(c2,1);k.box(x-.21*s,x+.21*s,y+.92*s,y+1.45*s,z-.1,z+.1,A);k.box(x-.27*s,x-.20*s,y+.75*s,y+1.40*s,z-.06,z+.06,A);k.box(x+.20*s,x+.27*s,y+.75*s,y+1.40*s,z-.06,z+.06,A);k.box(x-.17*s,x-.02*s,y+.06,y+.94*s,z-.08,z+.08,B);k.box(x+.02*s,x+.17*s,y+.06,y+.94*s,z-.08,z+.08,B)
def rack(k,x0,x1,y,z):
    m=k.mat('#777b80',1);k.box(x0,x1,y+1.5,y+1.53,z-.012,z+.012,m);k.box(x0,x0+.03,y,y+1.52,z-.012,z+.012,m);k.box(x1-.03,x1,y,y+1.52,z-.012,z+.012,m);C=['#d94f70','#2f6fd0','#f2b23a','#2aa58a','#7d4fd0','#f07a3c','#e9e4da','#30333c'];n=int((x1-x0)/.075)
    for i in range(1,n):a=x0+(x1-x0)*i/n;k.box(a-.022,a+.022,y+.62+R.random()*.25,y+1.45,z-.18,z+.18,k.mat(R.choice(C),1))
P='#e6e2da'  # paint: tinted later
def m0(k):# white city: long round balconies
    w=k.mat(P,0,1,.05);H=[]
    for f in(0,3.2):H+=[(.35,3.35,f+.12,f+2.55),(4.35,5.95,f+1.0,f+2.35)]
    holes(k,H,w)
    for j,f in enumerate((0,3.2)):
        window(k,.35,f+.12,3.0,2.43,'#eceae5',('#e9e6df',.35 if j else .0),'open' if j else 'half',div=3,sill=False);window(k,4.35,f+1.0,1.6,1.35,'#eceae5',('#e9e6df',.0 if j else .55),'lamp' if j else 'full')
        k.box(-.2,3.95,f-.10,f+.10,0,1.15,w);k.box(-.2,3.95,f+.10,f+1.0,1.05,1.15,w);k.box(3.85,3.95,f-.10,f+1.0,-.2,1.15,w);k.box(-.2,3.98,f+1.0,f+1.05,1.02,1.18,k.mat('#d2cec5'))
        ac(k,4.95,f+.28) if j==0 else ac(k,4.4,f+.3)
        k.box(.7,.98,f+.10,f+.75,.75,1.0,k.mat('#b5674a'))
        for i in range(7):a=i*.9;k.box(.84+math.cos(a)*.16-.07,.84+math.cos(a)*.16+.07,f+.72+i*.07,f+.92+i*.07,.86+math.sin(a)*.12,.92+math.sin(a)*.12,k.mat('#4c7a3a'))
    k.cyl(6.2,0,.07,.05,6.4,'y',k.mat('#cfcbc2'))
def m1(k):# block of the sixties with rolling shutters, air conditioners and closed balconies
    w=k.mat(P,0,1,.09);H=[]
    for f in(0,3.2):H+=[(.75,2.35,f+.95,f+2.35),(3.55,6.0,f+.9,f+2.45)]
    holes(k,H,w)
    for j,f in enumerate((0,3.2)):
        window(k,.75,f+.95,1.6,1.4,'#dedcd6',('#d8d3c6',.45 if j else .85),'full' if j else None)
        # closed balcony with white plastic shutters
        k.box(3.4,6.15,f-.08,f+.9,0,.55,w);k.box(3.4,6.15,f+2.45,f+2.62,0,.55,w)
        for i in range(5):
            a=3.45+i*.53;c='#e4e1d8' if (i+j)%3 else '#cfcabd'
            if (i*2+j)%5==1:k.box(a,a+.5,f+.95,f+2.42,.3,.33,k.mat('#2b2f36',1));continue
            for s in range(19):k.box(a,a+.5,f+.93+s*.079,f+.995+s*.079,.42+(i%2)*.05,.44+(i%2)*.05,k.mat(c))
            k.box(a-.02,a+.01,f+.9,f+2.45,.38,.52,k.mat('#c5c1b6'))
        ac(k,1.0,f+.22) if j else ac(k,.3,f+2.42)
        k.box(0,6.4,f-.06,f+.04,0,.035,k.mat('#cbc6bb',0,1,.05))
    k.cyl(2.75,0,.09,.055,6.4,'y',k.mat('#bdb9ae'))
def m2(k):# new apartments: stone, big sliding doors, glass rails
    st=k.mat('#d9cdb8',0,.75,.06);H=[]
    for f in(0,3.2):H+=[(.4,3.6,f+.08,f+2.6),(4.5,5.7,f+.55,f+2.5)]
    holes(k,H,st)
    for f in(0,3.2):
        for i in range(6):k.box(0,6.4,f+i*.533-.006,f+i*.533+.006,0,.004,k.mat('#a99d88'))
        for i in range(8):k.box(i*.8-.006,i*.8+.006,f,f+3.2,0,.004,k.mat('#a99d88'))
    for j,f in enumerate((0,3.2)):
        window(k,.4,f+.08,3.2,2.52,'#33363b',None,'half' if j else 'open',div=2,depth=.25,sill=False);window(k,4.5,f+.55,1.2,1.95,'#33363b',('#54585f',.3 if j else 0),'lamp',div=1,sill=False)
        k.box(.05,4.0,f-.16,f+.08,0,1.5,k.mat('#f0ede7'));glassrail(k,.08,3.97,f+.08,1.45);k.box(3.94,3.99,f+.08,f+1.1,0,1.45,k.mat('#a9c0c4',.75))
        k.box(1.0,1.55,f+.08,f+.5,.9,1.3,k.mat('#4a4d52'));k.box(1.0,1.55,f+.5,f+.95,1.22,1.3,k.mat('#4a4d52'))
def m3(k):# old Jaffa and Neve Tzedek: arches, wooden shutters, iron rails
    w=k.mat('#e4d3b5',0,1,.14,5.);H=[]
    for f in(0,3.2):H+=[(1.0,2.2,f+.2,f+2.05),(4.2,5.4,f+.2,f+2.05)]
    holes(k,H,w)
    for j,f in enumerate((0,3.2)):
        for q,(x) in enumerate((1.0,4.2)):
            # arch head
            for s in range(10):
                a0=math.pi*s/10;a1=math.pi*(s+1)/10;c=x+.6
                k.quad([(c+math.cos(a0)*.6,f+2.05+math.sin(a0)*.42,.03),(c+math.cos(a0)*.76,f+2.05+math.sin(a0)*.58,.03),(c+math.cos(a1)*.76,f+2.05+math.sin(a1)*.58,.03),(c+math.cos(a1)*.6,f+2.05+math.sin(a1)*.42,.03)],k.mat('#f3ebdc'))
                k.quad([(c,f+2.05,.02),(c+math.cos(a0)*.6,f+2.05+math.sin(a0)*.42,.02),(c+math.cos(a1)*.6,f+2.05+math.sin(a1)*.42,.02)],k.mat('#50707a',.8))
            window(k,x,f+.2,1.2,1.85,'#f2efe8',None,('open','full','half','lamp')[(j*2+q)%4],div=2,sill=False)
            c='#3f8f93' if (j+q)%2 else '#4a7fa8';op=(j*2+q)%3!=2
            for sd in(-1,1):
                a=x-.62 if sd<0 else x+1.22
                if op:
                    k.box(a,a+.02+.58,f+.2,f+2.05,.03,.07,k.mat(c))
                    for s in range(20):k.box(a+.06,a+.54,f+.28+s*.087,f+.33+s*.087,.07,.092,k.mat(c))
                else:
                    a=x if sd<0 else x+.6;k.box(a+.01,a+.59,f+.2,f+2.05,-.02,.03,k.mat(c))
                    for s in range(20):k.box(a+.06,a+.54,f+.28+s*.087,f+.33+s*.087,.03,.05,k.mat(c))
            k.box(x-.35,x+1.55,f+.04,f+.18,0,.62,k.mat('#d8cdb8'));rail(k,x-.33,x+1.53,f+.18,.58,.95,'#23272b',.10);rail(k,x-.33,x-.32,f+.18,.3,.95,'#23272b')
            for b in(x-.2,x+1.25):k.quad([(b,f+.04,.0),(b+.12,f+.04,.0),(b+.12,f+.04,.5),(b,f+.04,.5)],k.mat('#cbbfa8'));k.box(b,b+.12,f-.22,f+.04,0,.14,k.mat('#d8cdb8'))
        k.box(0,6.4,f-.10,f+.06,0,.10,k.mat('#f0e6d3'));k.box(0,6.4,f-.04,f+.02,0,.16,k.mat('#f0e6d3'))
def m4(k):# glass tower
    G=k.mat('#1d2a35',1);k.box(0,6.4,0,6.4,-.1,-.02,G);M=k.mat('#7f8a93')
    for j,f in enumerate((0,3.2)):
        k.box(0,6.4,f,f+.62,-.03,-.012,k.mat('#33475a',.85));k.box(0,6.4,f+.60,f+.66,-.02,.05,M);k.box(0,6.4,f-.03,f+.03,-.02,.05,M)
        for i in range(4):
            if (i*3+j*2)%5==1:
                for s in range(14):k.box(i*1.6+.05,i*1.6+1.55,f+3.12-s*.09-.055,f+3.12-s*.09,-.016,-.012,k.mat('#aab4ba',.6))
            if (i+j)%4==2:k.box(i*1.6+.3,i*1.6+1.2,f+.7,f+1.5,-.018,-.012,k.mat('#4a5663',1))
    for i in range(5):k.box(i*1.6-.03,i*1.6+.03,0,6.4,-.02,.10,M)
def m5(k):# office with long bands
    B=k.mat('#d7d9da',0,.8,.03)
    for j,f in enumerate((0,3.2)):
        k.box(0,6.4,f-.15,f+1.05,-.3,.12,B);k.box(0,6.4,f+2.85,f+3.05,-.3,.12,B)
        for i in range(4):k.box(i*1.6-.006,i*1.6+.006,f-.15,f+1.05,.115,.124,k.mat('#8f9396'))
        k.box(0,6.4,f+1.02,f+1.08,-.2,.2,k.mat('#eef0f0'));k.box(0,6.4,f+1.05,f+2.85,-.9,-.85,k.mat('#28313a',1))
        for i in range(4):
            k.box(i*1.6-.035,i*1.6+.035,f+1.05,f+2.85,-.22,-.08,k.mat('#3a4046'))
            if (i+j*2)%3==0:
                for s in range(16):k.box(i*1.6+.05,i*1.6+1.55,f+2.8-s*.1-.04,f+2.8-s*.1,-.28,-.26,k.mat('#c9ced0',1))
            if (i+j)%3==1:k.box(i*1.6+.2,i*1.6+1.3,f+1.05,f+1.75,-.7,-.5,k.mat('#59636d',1))
            if (i+j)%4==3:k.box(i*1.6+.5,i*1.6+.95,f+1.1,f+2.0,-.6,-.45,k.mat('#b9895a',1))
        k.box(0,6.4,f+2.74,f+2.8,-.75,-.4,k.mat('#f4f1e6',1))
def m6(k):# high living tower: white floors, all glass, deep balconies
    wh=k.mat('#f2f1ee',0,.35,.02)
    k.box(0,6.4,0,6.4,-.95,-.9,k.mat('#26303a',1))
    for j,f in enumerate((0,3.2)):
        k.box(0,6.4,f-.17,f+.17,-1,.05,wh);k.box(-.1,4.5,f-.15,f+.15,0,1.35,wh)
        for i in range(5):k.box(i*1.6-.035,i*1.6+.035,f+.17,f+3.03,-.12,-.02,k.mat('#c3c8cc'))
        inn(k,.1,f+.17,3.0,2.8,-.1,'open' if j else 'half');inn(k,4.9,f+.17,1.4,2.8,-.1,'full' if j else 'lamp')
        glassrail(k,-.05,4.45,f+.15,1.3);k.box(4.4,4.5,f+.15,f+3.03,0,1.3,wh)
        k.box(2.1,2.9,f+.15,f+.6,.5,1.1,k.mat('#cfc7b8'));k.box(2.1,2.9,f+.6,f+1.0,.5,.62,k.mat('#cfc7b8'))
        for i in range(8):a=i*.8;k.box(.5+math.cos(a)*.2-.08,.5+math.cos(a)*.2+.08,f+.55+i*.1,f+.75+i*.1,.8+math.sin(a)*.15,.86+math.sin(a)*.15,k.mat('#4a7b45'))
        k.box(.32,.68,f+.15,f+.6,.65,1.0,k.mat('#e8e6e0'))
def m7(k):# workshop: ribbed metal and high windows
    k.box(0,6.4,0,6.4,-1,-.04,k.mat('#c9ccc9',0,1,.08));c=k.mat('#c9ccc9',0,1,.06)
    for i in range(32):k.box(i*.2,i*.2+.1,0,6.4,-.05,0,c)
    for f in(1.9,):
        for x in(.6,3.8):
            k.box(x-.06,x+2.06,f-.06,f+1.06,-.05,.05,k.mat('#6d7278'));k.box(x,x+2,f,f+1,.0,.055,k.mat('#39464f',1))
            for i in range(5):k.box(x+i*.5-.02,x+i*.5+.02,f,f+1,.05,.08,k.mat('#6d7278'))
            k.box(x,x+2,f+.48,f+.52,.05,.08,k.mat('#6d7278'))
    k.box(0,6.4,4.9,5.1,-.05,.12,k.mat('#8c9196'));k.cyl(3.2,0,.1,.07,6.4,'y',k.mat('#8c9196'));k.box(2.3,3.0,3.5,4.1,.0,.4,k.mat('#b5b9ba'))
def awning(k,x0,x1,y,c1,c2,d=1.35):
    n=max(4,int((x1-x0)/.32))
    for i in range(n):
        a=x0+(x1-x0)*i/n;b=x0+(x1-x0)*(i+1)/n;m=k.mat(c1 if i%2 else c2,0,.0);k.quad([(a,y-.55,d),(b,y-.55,d),(b,y,0.05),(a,y,0.05)],m);k.box(a,b,y-.75,y-.55,d-.012,d+.012,m)
def shopf(k,x0,x1,H,kind,sign,frame='#2b2e33'):
    F=k.mat(frame);k.box(x0+.1,x1-.1,.0,H-1.05,-2.6,-2.55,k.mat({'fash':'#efe3da','cafe':'#c9a581','deli':'#e2e7e2','salon':'#e8dcea'}[kind],1));k.box(x0+.1,x1-.1,-.02,.02,-2.6,0,k.mat('#b79f84',1));k.box(x0+.1,x1-.1,H-1.1,H-1.05,-2.6,0,k.mat('#f4efe6',1))
    k.box(x0,x1,H-.27,H+.03,-.4,.0,k.mat(P,0,1,.05));k.box(x0,x1,H-1.05,H-.25,-.2,.10,k.mat(sign,0,.9));k.box(x0,x0+.14,0,H-1.05,-.25,.06,F);k.box(x1-.14,x1,0,H-1.05,-.25,.06,F);k.box(x0,x1,0,.30,-.15,.05,F)
    n=3;w=(x1-x0-.28)/n
    for i in range(n+1):k.box(x0+.14+i*w-.03,x0+.14+i*w+.03,.3,H-1.05,-.12,.0,F)
    k.box(x0+.14,x1-.14,H-1.5,H-1.44,-.12,.0,F)
    # letters on the sign, as light shapes
    L=k.mat('#fff7e6',0,0);x=x0+.5
    for i in range(9):
        q=.12+R.random()*.14
        if i in(4,):x+=.18;continue
        k.box(x,x+q,H-.82,H-.46,.10,.13,L)
        if R.random()>.45:k.box(x+.045,x+q-.02,H-.74,H-.56,.125,.135,k.mat(sign,0,.9))
        x+=q+.07
    if kind=='fash':
        mannequin(k,x0+.75,.32,-.7,'#d9486e','#2c3350');mannequin(k,x0+1.45,.32,-.8,'#f4efe4','#c79a5f');mannequin(k,x1-.8,.32,-.7,'#2f73c9','#e8e2d6');rack(k,x0+1.9,x1-1.2,.05,-1.9)
        for i in range(5):k.box(x0+.4+i*.7,x0+.55+i*.7,H-1.18,H-1.1,-1.2,-1.0,k.mat('#fff6df',1))
    if kind=='cafe':
        k.box(x0+.3,x1-.4,.05,1.05,-2.0,-1.5,k.mat('#7a4f34',1));k.box(x0+.3,x1-.4,1.05,1.12,-2.05,-1.4,k.mat('#efe7da',1))
        for i in range(6):k.box(x0+.5+i*.5,x0+.8+i*.5,1.12,1.45+R.random()*.2,-1.9,-1.7,k.mat(R.choice(['#d8b27a','#b8743f','#f0e4cb','#7f9f6a']),1))
        for i in range(3):k.cyl(x0+.8+i*1.05,H-1.75,-1.3,.14,.2,'y',k.mat('#f7d58a',1));k.box(x0+.795+i*1.05,x0+.805+i*1.05,H-1.55,H-1.1,-1.3,-1.29,k.mat('#33302c',1))
        for i in range(3):k.box(x0+.5+i*1.1,x0+1.4+i*1.1,1.85,2.35,-2.5,-2.45,k.mat('#2f3a35',1))
    if kind=='deli':
        for r in range(3):
            for i in range(9):k.box(x0+.35+i*.37,x0+.68+i*.37,.35+r*.6,.75+r*.6,-1.4,-1.1,k.mat(R.choice(['#e0483e','#f2a531','#6fae3f','#f0d64a','#8a4fa3','#e9e2d2','#3f8fc9']),1))
            k.box(x0+.3,x1-.3,.28+r*.6,.33+r*.6,-1.5,-1.0,k.mat('#c9ccd0',1))
    if kind=='salon':
        for i in range(3):k.box(x0+.5+i*1.1,x0+1.2+i*1.1,1.0,2.3,-2.5,-2.45,k.mat('#c4d3da',1));k.box(x0+.6+i*1.1,x0+1.1+i*1.1,.05,.95,-1.8,-1.3,k.mat('#b24a7e',1))
def m8(k):
    w=k.mat(P,0,1,.05);holes(k,[(.25,3.85,0,3.75),(4.15,7.75,0,3.75)],w);shopf(k,.25,3.85,3.75,'fash','#d6d2ca');shopf(k,4.15,7.75,3.75,'cafe','#d6d2ca','#5b3a28');awning(k,4.15,7.75,2.95,'#e9e2d4','#cf5a3c')
def m9(k):
    w=k.mat(P,0,1,.05);holes(k,[(.25,3.85,0,3.75),(4.15,7.75,0,3.75)],w);shopf(k,.25,3.85,3.75,'deli','#d6d2ca','#e6e4df');awning(k,.25,3.85,2.95,'#eee9dd','#3f8a63',1.6);shopf(k,4.15,7.75,3.75,'salon','#d6d2ca','#c9a24a')
def m10(k):# house on pillars, entrance and a hedge
    w=k.mat(P,0,1,.05);k.box(0,8,3.0,4.0,-3,0,w);k.box(0,8,0,4,-3.05,-3,k.mat('#b9b4aa',0,1));
    for x in(.0,2.7,7.6):k.box(x,x+.4,0,3.0,-.45,-.05,w)
    k.box(3.6,6.9,0,3.0,-1.6,-1.5,k.mat('#c8b89c'));k.box(4.5,5.7,0,2.35,-1.52,-1.44,k.mat('#3a3f45'));k.box(4.58,5.08,.08,2.27,-1.46,-1.42,k.mat('#41525a',1));k.box(5.12,5.62,.08,2.27,-1.46,-1.42,k.mat('#41525a',1));k.box(5.9,6.7,1.0,1.9,-1.5,-1.38,k.mat('#8f979d'))
    for i in range(3):
        for j in range(4):k.box(5.95+i*.25,6.15+i*.25,1.05+j*.21,1.22+j*.21,-1.38,-1.36,k.mat('#c5cbd0'))
    k.box(4.2,6.0,2.5,2.62,-1.5,-.6,k.mat('#efece4'));k.box(4.9,5.3,2.44,2.5,-1.2,-1.0,k.mat('#fff3d2',1))
    for i in range(150):x=R.random()*3.9+(0 if R.random()<.6 else 6.2-.0);x=min(7.95,x);y=.05+R.random()*.85;k.box(x-.07,x+.07,y-.05,y+.07,-.28+R.random()*.3,-.2+R.random()*.34,k.mat(R.choice(['#3f6d33','#4f8040','#35602c','#5c8d47'])))
    k.box(0,3.9,0,.12,-.3,.1,k.mat('#c9c3b6'));k.box(6.9,8,0,.12,-.3,.1,k.mat('#c9c3b6'))
def m11(k):# glass lobby
    k.box(0,8,3.4,4.0,-1,.25,k.mat('#c3c9cd',0,.5));k.box(0,8,0,3.4,-3.5,-3.4,k.mat('#d9c7a8',1));k.box(0,8,-.02,.02,-3.5,0,k.mat('#8f8a84',1));k.box(1.0,3.4,.02,1.1,-2.6,-2.1,k.mat('#5b3f2c',1));k.box(4.6,6.6,.4,2.6,-3.38,-3.3,k.mat('#3b7f8f',1))
    for i in range(6):k.box(i*1.6-.04,i*1.6+.04,0,3.4,-.18,.0,k.mat('#4a5157'))
    for y in(.0,2.5):k.box(0,8,y,y+.08,-.18,.0,k.mat('#4a5157'))
    k.box(3.0,5.0,2.62,2.8,0,1.5,k.mat('#dfe3e5'))
    for i in range(5):k.box(.8+i*1.6,1.1+i*1.6,3.3,3.36,-1.6,-1.3,k.mat('#fff4dc',1))
    for x in(.4,7.2):
        k.box(x-.02,x+.42,0,.55,.35,.8,k.mat('#6f757a'))
        for i in range(16):a=i*.8;k.box(x+.2+math.cos(a)*.2-.09,x+.2+math.cos(a)*.2+.09,.55+i*.05,.75+i*.055,.57+math.sin(a)*.2-.02,.6+math.sin(a)*.2+.02,k.mat(R.choice(['#3f6d33','#55884a'])))
def m12(k):# garages and doors
    w=k.mat(P,0,1,.10,5.);holes(k,[(.4,3.4,0,2.9),(4.1,5.1,0,2.2),(5.9,7.5,1.2,2.3)],w)
    for s in range(29):k.box(.4,3.4,s*.1+.008,s*.1+.092,-.14,-.10-(s%2)*.008,k.mat('#8fa0a8'))
    k.box(4.1,5.1,0,2.2,-.14,-.10,k.mat('#4d5a52'));k.box(4.9,4.96,1.0,1.12,-.1,-.05,k.mat('#c9b26a'));window(k,5.9,1.2,1.6,1.1,'#b9b9b4',None,None)
    for i in range(12):k.box(5.95+i*.135,5.965+i*.135,1.2,2.3,-.02,.0,k.mat('#4a4d50'))
    k.box(0,8,3.35,3.55,0,.08,k.mat('#cfcabf',0,1));k.box(0,8,0,.35,0,.03,k.mat('#a9a499',0,.6,.1))
def m13(k):# small old house: arched door, bars, pots
    w=k.mat('#e4d3b5',0,1,.15,4.);holes(k,[(1.0,2.2,0,2.4),(3.4,4.6,.9,2.4),(5.9,7.1,.9,2.4)],w)
    k.box(1.0,2.2,0,2.4,-.2,-.16,k.mat('#3c7f8c'))
    for a in(1.08,1.64):
        for y in(.2,1.3):k.box(a,a+.48,y,y+.9,-.16,-.13,k.mat('#35707c'))
    for x in(1.0,3.4,5.9):
        for s in range(10):
            a0=math.pi*s/10;a1=math.pi*(s+1)/10;c=x+.6
            k.quad([(c+math.cos(a0)*.6,2.4+math.sin(a0)*.4,.03),(c+math.cos(a0)*.78,2.4+math.sin(a0)*.58,.03),(c+math.cos(a1)*.78,2.4+math.sin(a1)*.58,.03),(c+math.cos(a1)*.6,2.4+math.sin(a1)*.4,.03)],k.mat('#f1e8d6'));k.quad([(c,2.4,.02),(c+math.cos(a0)*.6,2.4+math.sin(a0)*.4,.02),(c+math.cos(a1)*.6,2.4+math.sin(a1)*.4,.02)],k.mat('#3b4d52',.8))
    for x in(3.4,5.9):
        window(k,x,.9,1.2,1.5,'#efe9dc',None,'half')
        for i in range(9):k.box(x+.04+i*.137,x+.06+i*.137,.9,2.4,.03,.05,k.mat('#2b2e31'))
    for x in(.45,2.55,5.2):
        k.box(x-.16,x+.16,0,.36,.06,.38,k.mat('#b8643f'))
        for i in range(18):a=i*.75;k.box(x+math.cos(a)*.18-.06,x+math.cos(a)*.18+.06,.34+i*.03,.46+i*.035,.22+math.sin(a)*.14-.02,.24+math.sin(a)*.14+.02,k.mat(R.choice(['#4d7d3b','#d65a86','#3f6d33','#6c9a4d'])))
    k.box(0,8,0,.5,0,.05,k.mat('#c4b393',0,.8,.1));k.box(0,8,3.55,3.75,0,.12,k.mat('#f0e6d3'))
def m14(k):# flat roof seen from above: white coat, seams, stains
    k.quad([(0,0,0),(8,0,0),(8,8,0),(0,8,0)],k.mat('#dcd9d2',0,.3,.16,1.6))
    for i in range(9):k.box(i-.03,i+.03,0,8,0,.006,k.mat('#c3c0b8',0,.3,.1))
    for i in range(3):k.box(0,8,i*4-.03,i*4+.03,0,.006,k.mat('#c3c0b8',0,.3,.1))
def m15(k):# roof tiles
    for r in range(12):
        for c in range(16):
            x=c*.25;y=r*.34;m=k.mat(R.choice(['#c4694a','#b85d40','#cf7a57','#bd6546','#d08463']),0,.35);n=6
            for i in range(n):
                a0=math.pi*i/n;a1=math.pi*(i+1)/n;k.quad([(x+.125-math.cos(a0)*.12,y,math.sin(a0)*.07+.05),(x+.125-math.cos(a1)*.12,y,math.sin(a1)*.07+.05),(x+.125-math.cos(a1)*.105,y+.38,math.sin(a1)*.06),(x+.125-math.cos(a0)*.105,y+.38,math.sin(a0)*.06)],m)
    k.quad([(0,0,0),(4,0,0),(4,4.08,0),(0,4.08,0)],k.mat('#6d3b2a'))
MOD=[(m0,6.4,6.4),(m1,6.4,6.4),(m2,6.4,6.4),(m3,6.4,6.4),(m4,6.4,6.4),(m5,6.4,6.4),(m6,6.4,6.4),(m7,6.4,6.4),(m8,8,4),(m9,8,4),(m10,8,4),(m11,8,4),(m12,8,4),(m13,8,4),(m14,8,8),(m15,4,4.08)]
Z0,Z1=-1.,1.6
def mats(k,mode):
    L=[]
    for i,(c,g,t,n,sc) in enumerate(k.mats):
        m=bpy.data.materials.new(f'{mode}{i}');m.use_nodes=True;N=m.node_tree;N.nodes.clear();o=N.nodes.new('ShaderNodeOutputMaterial');e=N.nodes.new('ShaderNodeEmission');N.links.new(e.outputs[0],o.inputs[0])
        if mode=='c':
            if n>0:
                tc=N.nodes.new('ShaderNodeTexCoord');q=N.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc*.35;q.inputs['Detail'].default_value=6;mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.35,1);N.links.new(tc.outputs['Object'],mp.inputs[0]);N.links.new(mp.outputs[0],q.inputs['Vector']);r=N.nodes.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=1-n*2;r.inputs['To Max'].default_value=1+n*.5;N.links.new(q.outputs[0],r.inputs[0]);x=N.nodes.new('ShaderNodeVectorMath');x.operation='SCALE';x.inputs[0].default_value=c;N.links.new(r.outputs[0],x.inputs['Scale']);N.links.new(x.outputs[0],e.inputs[0])
            else:e.inputs[0].default_value=(*c,1)
        elif mode=='n':
            b=N.nodes.new('ShaderNodeBevel');b.samples=6;b.inputs[0].default_value=.018;v=N.nodes.new('ShaderNodeVectorMath');v.operation='MULTIPLY_ADD';v.inputs[1].default_value=(.5,.5,.5);v.inputs[2].default_value=(.5,.5,.5);N.links.new(b.outputs[0],v.inputs[0]);N.links.new(v.outputs[0],e.inputs[0])
        elif mode=='a':
            a=N.nodes.new('ShaderNodeAmbientOcclusion');a.samples=10;a.inputs['Distance'].default_value=1.6;N.links.new(a.outputs['AO'],e.inputs[0])
        elif mode=='g':
            tc=N.nodes.new('ShaderNodeTexCoord');s=N.nodes.new('ShaderNodeSeparateXYZ');N.links.new(tc.outputs['Object'],s.inputs[0]);r=N.nodes.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=Z0;r.inputs['From Max'].default_value=Z1;N.links.new(s.outputs[2],r.inputs[0]);c2=N.nodes.new('ShaderNodeCombineXYZ');c2.inputs[0].default_value=g;c2.inputs[1].default_value=t;N.links.new(r.outputs[0],c2.inputs[2]);N.links.new(c2.outputs[0],e.inputs[0])
        L.append(m)
    return L
for i,(f,W,H) in enumerate(MOD):
    if ONLY and str(i) not in ONLY.split(','):continue
    R.seed(10+i);s=reset();k=K(W,H);f(k);me=bpy.data.meshes.new('m');V=[];F=[];M=[]
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            b=len(V);V+=[(x+dx*W,y+dy*H,z) for x,y,z in k.v];F+=[tuple(b+a for a in q) for q in k.f];M+=k.m
    me.from_pydata(V,[],F);me.polygons.foreach_set('material_index',M);o=bpy.data.objects.new('o',me);s.collection.objects.link(o)
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=max(W,H);co=bpy.data.objects.new('c',cam);co.location=(W/2,H/2,20);s.collection.objects.link(co);s.camera=co;s.render.resolution_x=RES;s.render.resolution_y=RES;s.render.pixel_aspect_x=1;s.render.pixel_aspect_y=1
    if W!=H:
        # non square pieces are squeezed into the square picture
        s.render.pixel_aspect_x=W/H if W>H else 1;s.render.pixel_aspect_y=H/W if H>W else 1;cam.ortho_scale=W if W>=H else H
    for mode,sp in(('c',24),('n',16),('a',20),('g',16)):
        me.materials.clear()
        for m in mats(k,mode):me.materials.append(m)
        me.polygons.foreach_set('material_index',M);s.cycles.samples=sp;s.render.filepath=f'{OUT}{i:02d}{mode}.png';bpy.ops.render.render(write_still=True)
    print('done',i,len(F),flush=True)
