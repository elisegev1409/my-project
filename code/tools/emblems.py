# the light of every rank, rendered as jewelry: from a small spark to a winged crown
import sys,math,random
sys.path.insert(0,'/home/claude/work/v5/tools')
from kit import *
import bpy
from mathutils import Vector
S=math.sin;C=math.cos;PI=math.pi
def torus(R,r,m,loc=(0,0,0),rot=(0,0,0),n=160,k=20,wob=None):
    v=[];f=[]
    for i in range(n):
        a=i/n*2*PI;rr=r*(wob(a) if wob else 1)
        for j in range(k):
            b=j/k*2*PI;v.append(((R+rr*C(b))*C(a),(R+rr*C(b))*S(a),rr*S(b)))
    for i in range(n):
        for j in range(k):f.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    return ob(mesh(v,f,'t',True),m,loc,rot)
def lathe(L,n,m,loc=(0,0,0),rot=(0,0,0),smooth=False,sx=1):
    v=[];f=[]
    for r,z in L:
        for j in range(n):
            a=(j+.5)/n*2*PI;v.append((r*C(a)*sx,r*S(a),z))
    for i in range(len(L)-1):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f.append(tuple(range(n))[::-1]);f.append(tuple((len(L)-1)*n+j for j in range(n)))
    return ob(mesh(v,f,'l',smooth),m,loc,rot)
def gem(r,m,loc,rot=(0,0,0),n=16):
    return lathe([(.001,-r*.72),(r*.55,-r*.30),(r,-.02*r),(r,.04*r),(r*.80,.22*r),(r*.55,.34*r)],n,m,loc,rot)
def star(R,m,loc,rot=(0,0,0),p=4,q=.13):
    v=[(0,-.05*R,0),(0,.05*R,0)];f=[]
    for i in range(p*2):
        a=i/(p*2)*2*PI+PI/2;r=R if i%2==0 else R*q;v.append((r*C(a),0,r*S(a)))
    n=p*2
    for i in range(n):f+=[(0,2+i,2+(i+1)%n),(1,2+(i+1)%n,2+i)]
    return ob(mesh(v,f,'s'),m,loc,rot)
def feather(L,w,m,loc,rot):
    v=[];f=[];N=14
    for i in range(N+1):
        t=i/N;ww=w*(S(PI*min(1,t*1.02+.03))**.55)*(1-.35*t);z=.10*S(t*PI)*w*2
        v+=[(t*L,-ww*.06-z*.3,-ww),(t*L,-z-.02,0),(t*L,-ww*.06-z*.3,ww)]
    for i in range(N):
        for j in range(2):f.append((i*3+j,i*3+3+j,i*3+4+j,i*3+1+j))
    o=ob(mesh(v,f,'f',True),m,loc,rot);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.022;return o
def gold(n='gold',c='#ffb52e',r=.16):return mat(n,c,r,metal=1)
def jewel(n,c,d=1.1,ior=1.5):return mat(n,c,.025,trans=1,ior=ior)
def spark():
    g=jewel('g','#ff9dc2',.55,1.32);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.78);o=bpy.context.object;o.data.materials.append(g);o.rotation_euler=(.3,.2,.4)
    ball(.26,mat('e','#ff4f8f',.4,emit=5),(0,0,0));star(1.35,mat('st','#ff9fc4',.3,emit=1.5),(0,.9,0));star(.95,mat('st2','#ffd9e8',.3,emit=1.6),(0,.88,0),(0,PI/4,0))
def glow():
    ball(.92,mat('fr','#ffe3bd',.22,trans=1,ior=1.10),(0,0,.12));ball(.40,mat('e','#ff9a2e',.4,emit=4.5),(0,0,.12));torus(.60,.075,gold(),(0,0,-.80));torus(.40,.05,gold(),(0,0,-.98));lathe([(.42,-1.02),(.30,-1.16),(.34,-1.24)],48,gold(),smooth=True)
    for i in range(3):torus(1.18+i*.12,.012,mat('r%d'%i,['#ffd9a0','#ffc4d8','#c9d8ff'][i],.2,emit=1.4),(0,.3,.12),(PI/2,0,0))
def prism():
    g=jewel('g','#d9ecff',.2,1.42);lathe([(.001,-1.25),(.66,-.18),(.70,.10),(.34,.92),(.20,1.02)],6,g,(0,0,0),(0,0,.3))
    for i,c in enumerate(['#ff4d6d','#ff9a3d','#ffe14d','#3de09a','#3da5ff','#8a5cff']):
        r=1.02+i*.085;pts=[(r*C(a),.42,r*S(a)-.35) for a in [PI*.06+k/40*PI*.88 for k in range(41)]];tube(pts,.040,mat('c%d'%i,c,.22,emit=1.1))
    ball(.12,mat('e','#ffd6f2',.4,emit=5),(0,0,.1))
def aura():
    ball(.34,mat('e','#ff9ed2',.3,emit=4),(0,0,0));ball(.60,jewel('b','#ffd9f0',.3,1.12),(0,0,0))
    torus(1.12,.13,jewel('p','#ff6fb0',1.0),(0,0,0),(PI/2-.55,.35,0));torus(1.12,.13,jewel('q','#5b8dff',1.0),(0,0,0),(PI/2+.55,-.35,0))
    for i in range(10):
        a=i/10*2*PI;ball(.055,mat('m%d'%(i%2),['#ffd1e4','#cfe0ff'][i%2],.2,emit=3),(1.42*C(a),.2,1.42*S(a)))
def halo():
    ball(.66,jewel('b','#ffe9b8',.25,1.16),(0,0,0));ball(.28,mat('e','#ffb52e',.4,emit=5),(0,0,0))
    G=gold();torus(1.18,.10,G,(0,0,0),(PI/2-.42,.25,0));torus(1.36,.035,G,(0,0,0),(PI/2-.42,.25,0));R=Vector((0,0,0))
    import mathutils
    M=mathutils.Euler((PI/2-.42,.25,0)).to_matrix()
    for i in range(12):
        a=i/12*2*PI;p=M@Vector((1.27*C(a),1.27*S(a),0));(gem if i%2 else (lambda r,m,l,**k:ball(r,m,l)))(.10 if i%2 else .062,jewel('j%d'%(i%4),['#ff6f8f','#6fb0ff','#7fe0b0','#c79bff'][i%4],1.2) if i%2 else G,tuple(p),**({'rot':(PI/2,0,0)} if i%2 else {}))
def crownbody(G,z=0,sc=1,gems=('#e8203f','#2f6bff','#12b886','#a23dff')):
    n=180;v=[];f=[];P=7
    def top(a):
        t=(a/(2*PI)*P)%1;return .30+.62*(1-abs(t*2-1))**1.5
    for i in range(n):
        a=i/n*2*PI
        for k in range(9):
            u=k/8;h=-.42+u*(top(a)+.42);r=.90+.16*u*u+.02*S(u*PI)
            v.append((r*C(a)*sc,r*S(a)*sc,h*sc+z))
    for i in range(n):
        for k in range(8):f.append((i*9+k,((i+1)%n)*9+k,((i+1)%n)*9+k+1,i*9+k+1))
    o=ob(mesh(v,f,'cr',True),G);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.055*sc
    torus(.93*sc,.075*sc,G,(0,0,z-.42*sc));torus(.95*sc,.045*sc,G,(0,0,z-.16*sc))
    for i in range(P):
        a=(i+.5)/P*2*PI;r=1.06*sc;ball(.095*sc,mat('pe','#fff8ee',.12,coat=1),(r*C(a),r*S(a),z+(.92+.10)*sc))
    for i in range(14):
        a=(i+.5)/14*2*PI;c=gems[i%4];gem(.115*sc if i%2 else .085*sc,jewel('g%d%s'%(i%4,z),c,2.0),(.985*sc*C(a),.985*sc*S(a),z-.29*sc),(PI/2,0,a+PI/2),12)
def crown():
    G=gold('gold','#ffb01f',.13);crownbody(G,-.06,1.02);torus(1.42,.03,mat('h','#ffe39a',.2,emit=3.2),(0,.35,.05),(PI/2,0,0));ball(.30,mat('e','#ffe9b0',.4,emit=2.4),(0,0,.1))
def legend():
    G=gold('gold','#ffae1c',.11);R=gold('rose','#ff8a6a',.13);W=mat('wh','#fff7ea',.16,metal=.0,coat=1)
    for s in(1,-1):
        for i in range(9):
            t=i/8;a=.98-t*1.36;L=1.62-.62*t-.12*abs(t-.3);feather(L,.17-.05*t,[G,W,R][i%3],(s*.42,.34+i*.022,-.12-t*.36),(0,-a if s>0 else PI+a,0))
    crownbody(G,.60,.56);torus(.74,.055,G,(0,-.08,-.38),(PI/2,0,0));torus(.86,.02,mat('hh','#ffe9b0',.2,emit=4),(0,.0,-.38),(PI/2,0,0))
    gem(.60,jewel('dia','#dff0ff',.12,1.9),(0,-.16,-.38),(PI/2,0,0),16);ball(.12,mat('e','#ffffff',.4,emit=7),(0,.18,-.38))
    for i in range(12):
        a=i/12*2*PI;gem(.075,jewel('k%d'%(i%4),['#ff3d6e','#3d8bff','#19c99a','#b04dff'][i%4],2.),(.74*C(a),-.15,-.38+.74*S(a)),(PI/2,0,0),10)
    star(1.75,mat('st','#fff0c4',.3,emit=1.3),(0,.75,-.1),q=.05);star(1.2,mat('st2','#ffd3ea',.3,emit=1.2),(0,.74,-.1),(0,PI/4,0),q=.05)
E_=[spark,glow,prism,aura,halo,crown,legend]
i=int(sys.argv[1]);res=int(sys.argv[2]);spp=int(sys.argv[3]);reset();plainworld('#ffffff','#a9c0ff',1.15);E_[i]()
area((-3.2,-3.6,3.6),(0,0,0),2.2,2.2,'#fff3e2',420);area((3.6,-2.6,1.2),(0,0,0),1.4,3.,'#ffd0e4',210);area((-3.4,1.6,-.6),(0,0,0),1.2,3,'#bcd2ff',260);area((0,3.2,3.4),(0,0,0),3,1.2,'#ffffff',240);area((0,-5,-2.4),(0,0,0),3,1,'#ffe9f4',60)
s=bpy.context.scene;setup(spp,.0);s.render.film_transparent=True;s.cycles.film_transparent_glass=False;s.render.image_settings.color_mode='RGBA';c=bpy.data.cameras.new('c');c.lens=62;o=bpy.data.objects.new('c',c);z=1.05 if i in(4,5,3) else 0;link(o,(0,-6.4,z*.9+.35),(0,0,0));o.rotation_euler=(Vector((0,0,0.02))-o.location).to_track_quat('-Z','Y').to_euler();s.camera=o;s.render.resolution_x=s.render.resolution_y=res
s.cycles.max_bounces=12;s.cycles.transmission_bounces=10
s.render.filepath=f'/home/claude/work/v5/places/em{i}.png';bpy.ops.render.render(write_still=True);print('EMB',i,flush=True)
