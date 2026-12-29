# building blocks for the places: materials, arches, plants, clothes on hangers, cameras. everything is made here, nothing is downloaded
import bpy,math,random,sys,os
import numpy as np
from mathutils import Vector,Matrix,Euler,noise
rnd=random.Random(5);R=lambda a,b:rnd.uniform(a,b);TAU=math.tau
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def reset(seed=5):
    bpy.ops.wm.read_factory_settings(use_empty=True);rnd.seed(seed);MATS.clear();MESH.clear()
MATS={};MESH={}
def mat(name,col='#ffffff',rough=.5,metal=0,trans=0,emit=0,alpha=1,ior=1.45,coat=0,bump=None,tex=None,sub=0,sheen=0,spec=.5,two=None):
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');I=b.inputs;c=lin(col) if isinstance(col,str) else col
    I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Transmission Weight'].default_value=trans;I['IOR'].default_value=ior;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08;I['Alpha'].default_value=alpha;I['Sheen Weight'].default_value=sheen;I['Specular IOR Level'].default_value=spec
    if emit:I['Emission Color'].default_value=(*c,1);I['Emission Strength'].default_value=emit
    if sub:I['Subsurface Weight'].default_value=sub;I['Subsurface Scale'].default_value=.05
    N=t.nodes.new;L=t.links.new
    if tex or bump:
        g=N('ShaderNodeNewGeometry')
    if tex:tex(t,b,g,c)
    if bump:
        n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bump[0];n.inputs['Detail'].default_value=6;L(g.outputs['Position'],n.inputs['Vector']);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[1];bp.inputs['Distance'].default_value=.02;L(n.outputs[0],bp.inputs['Height']);L(bp.outputs[0],I['Normal'])
    MATS[name]=m;return m
def glass(name,col,dens=.85):
    # thin colored glass: sunlight goes through and takes the color with it
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;o=N('ShaderNodeOutputMaterial');mx=N('ShaderNodeMixShader');tr=N('ShaderNodeBsdfTransparent');gl=N('ShaderNodeBsdfGlossy');fr=N('ShaderNodeValue');c=lin(col);tr.inputs[0].default_value=(*[1-dens+dens*x for x in c],1);gl.inputs['Roughness'].default_value=.04;fr.outputs[0].default_value=.07;L(fr.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(gl.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0]);MATS[name]=m;return m
def leafmat(name,col,col2=None,tr=.45):
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;o=N('ShaderNodeOutputMaterial');b=N('ShaderNodeBsdfPrincipled');tl=N('ShaderNodeBsdfTranslucent');mx=N('ShaderNodeMixShader');mx.inputs[0].default_value=tr
    oi=N('ShaderNodeObjectInfo');cr=N('ShaderNodeMix');cr.data_type='RGBA';L(oi.outputs['Random'],cr.inputs['Factor']);a=lin(col);c=lin(col2 or col);cr.inputs[6].default_value=(*a,1);cr.inputs[7].default_value=(*c,1);L(cr.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;b.inputs['Specular IOR Level'].default_value=.45
    hs=N('ShaderNodeHueSaturation');hs.inputs['Value'].default_value=1.5;hs.inputs['Hue'].default_value=.485;L(cr.outputs[2],hs.inputs['Color']);L(hs.outputs[0],tl.inputs[0]);L(b.outputs[0],mx.inputs[1]);L(tl.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0]);MATS[name]=m;return m
def noisecol(scale,c2,amt=.5,detail=5,stretch=(1,1,1),rough=None):
    def f(t,b,g,c):
        N=t.nodes.new;L=t.links.new;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;L(g.outputs['Position'],mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;L(mp.outputs[0],n.inputs['Vector']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.35;r.inputs[2].default_value=.68;r.inputs[4].default_value=amt;L(n.outputs[0],r.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(r.outputs[0],mx.inputs['Factor']);mx.inputs[6].default_value=(*c,1);mx.inputs[7].default_value=(*lin(c2),1);L(mx.outputs[2],b.inputs['Base Color'])
        if rough:q=N('ShaderNodeMapRange');q.inputs[3].default_value=rough[0];q.inputs[4].default_value=rough[1];L(n.outputs[0],q.inputs[0]);L(q.outputs[0],b.inputs['Roughness'])
    return f
def tiles(size,c2,gap='#d8d4cc',mort=.012,bumpy=.0):
    # floor slabs with a thin joint, each one a slightly different tone
    def f(t,b,g,c):
        N=t.nodes.new;L=t.links.new;br=N('ShaderNodeTexBrick');br.offset=.0;br.inputs['Color1'].default_value=(*c,1);br.inputs['Color2'].default_value=(*lin(c2),1);br.inputs['Mortar'].default_value=(*lin(gap),1);br.inputs['Scale'].default_value=1/size;br.inputs['Mortar Size'].default_value=mort;br.inputs['Brick Width'].default_value=1;br.inputs['Row Height'].default_value=1;L(g.outputs['Position'],br.inputs['Vector']);L(br.outputs[0],b.inputs['Base Color'])
    return f
def planks(w,c2,c3):
    def f(t,b,g,c):
        N=t.nodes.new;L=t.links.new;br=N('ShaderNodeTexBrick');br.offset=.37;br.inputs['Color1'].default_value=(*c,1);br.inputs['Color2'].default_value=(*lin(c2),1);br.inputs['Mortar'].default_value=(*[x*.25 for x in lin(c3)],1);br.inputs['Scale'].default_value=1;br.inputs['Mortar Size'].default_value=.004;br.inputs['Brick Width'].default_value=2.2;br.inputs['Row Height'].default_value=w;L(g.outputs['Position'],br.inputs['Vector']);n=N('ShaderNodeTexNoise');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,22,1);L(g.outputs['Position'],mp.inputs[0]);n.inputs['Scale'].default_value=3;n.inputs['Detail'].default_value=8;L(mp.outputs[0],n.inputs['Vector']);mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';r=N('ShaderNodeMapRange');r.inputs[1].default_value=.4;r.inputs[2].default_value=.7;r.inputs[4].default_value=.55;L(n.outputs[0],r.inputs[0]);L(r.outputs[0],mx.inputs['Factor']);L(br.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*lin(c3),1);L(mx.outputs[2],b.inputs['Base Color'])
    return f
def link(o,loc=(0,0,0),rot=(0,0,0),sc=1):
    bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=(sc,)*3 if isinstance(sc,(int,float)) else sc;return o
def ob(me,m=None,loc=(0,0,0),rot=(0,0,0),sc=1,name='o'):
    o=bpy.data.objects.new(name,me)
    if m:
        if not me.materials:me.materials.append(m)
        else:o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    return link(o,loc,rot,sc)
def mesh(v,f,name='m',smooth=False):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(x) for x in v],[],f);me.validate()
    if smooth:me.shade_smooth()
    return me
def box(s,m,loc,rot=(0,0,0),bev=0,seg=3):
    import bmesh
    b=bmesh.new();bmesh.ops.create_cube(b,size=1);bmesh.ops.scale(b,vec=s,verts=b.verts)
    if bev:bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=seg,profile=.6,affect='EDGES')
    me=bpy.data.meshes.new('box');b.to_mesh(me);b.free()
    if bev:me.shade_smooth()
    return ob(me,m,loc,rot)
def cyl(r,h,m,loc,rot=(0,0,0),seg=64,r2=None,cap=True):
    import bmesh
    b=bmesh.new();bmesh.ops.create_cone(b,cap_ends=cap,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h);me=bpy.data.meshes.new('cyl');b.to_mesh(me);b.free()
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    return ob(me,m,loc,rot)
def ball(r,m,loc,seg=48,sc=1):
    import bmesh
    b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=r);me=bpy.data.meshes.new('ball');b.to_mesh(me);b.free();me.shade_smooth();return ob(me,m,loc,(0,0,0),sc)
def tube(pts,r,m,closed=False,res=10,flat=None):
    c=bpy.data.curves.new('tube','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res if res<6 else 4;c.resolution_u=4;c.use_fill_caps=True
    s=c.splines.new('POLY');s.points.add(len(pts)-1);s.use_cyclic_u=closed
    for q,p in zip(s.points,pts):q.co=(*p,1)
    o=bpy.data.objects.new('tube',c);c.materials.append(m);link(o)
    for s in c.splines:s.use_smooth=True
    return o
def arch(w,h,y,r,m,x=0,z=0,n=48,sq=1.):
    # a rib: straight legs, round top
    p=[];hw=w/2;leg=max(0,h-hw*sq)
    p.append((x-hw,y,z))
    for i in range(n+1):
        a=math.pi*(1-i/n);p.append((x+math.cos(a)*hw,y,z+leg+math.sin(a)*hw*sq))
    p.append((x+hw,y,z));return tube(p,r,m)
def sheet(fn,nu,nv,m,thick=0,smooth=True,closeu=False):
    v=[];f=[]
    for j in range(nv+1):
        for i in range(nu+1):v.append(fn(i/nu,j/nv))
    for j in range(nv):
        for i in range(nu):a=j*(nu+1)+i;f.append((a,a+1,a+nu+2,a+nu+1))
    me=mesh(v,f,'sheet',smooth);o=ob(me,m)
    if thick:q=o.modifiers.new('s','SOLIDIFY');q.thickness=thick;q.offset=0
    return o
# plants
def leafmesh(kind):
    if kind in MESH:return MESH[kind]
    v,f=[],[]
    def blade(L,Wd,curve,base=(0,0,0),yaw=0,pitch=.6,n=10,fold=.18,wave=0):
        o=len(v);x=0;z=0;a=pitch;ds=L/n
        for i in range(n+1):
            t=i/n;w=Wd*math.sin(math.pi*min(1,t*.94+.05))**.75*(1-t*.35);
            for s in(-1,0,1):
                dx=s*w;dz=abs(s)*w*fold+math.sin(t*14+s)*wave;p=Vector((dx,x,z+dz));p.rotate(Euler((0,0,yaw)));v.append(p+Vector(base))
            if i<n:
                for k in(0,1):q=o+i*3+k;f.append((q,q+1,q+4,q+3))
            x+=math.cos(a)*ds;z+=math.sin(a)*ds;a-=curve*ds/L
    if kind=='fern':
        for k in range(16):
            yaw=TAU*k/16+R(-.2,.2);L=R(.7,1.15);p=R(.7,1.35);cu=R(1.5,2.4);n=22;x=z=0;a=p
            for i in range(n):
                t=i/n;x+=math.cos(a)*L/n;z+=math.sin(a)*L/n;a-=cu/n
                if t>.12:
                    l=.26*math.sin(math.pi*min(1,t*.9+.12))**.8*L
                    for s in(-1,1):
                        b=Vector((0,x,z));b.rotate(Euler((0,0,yaw)));blade(l,.014*L,.5,b,yaw+s*1.15,a*.4-.1,3,.1)
    elif kind=='broad':
        for k in range(11):
            yaw=TAU*k/11+R(-.3,.3);H=R(.45,1.25);ln=R(.12,.45);b=Vector((0,ln,H));b.rotate(Euler((0,0,yaw)));o=len(v)
            for s in(-1,1):v.append(Vector((s*.008,0,0)));v.append(b+Vector((s*.006,0,0)))
            f.append((o,o+2,o+3,o+1));blade(R(.55,.9),R(.13,.21),R(1.3,2.3),b,yaw,R(.15,.8),12,.22,.006)
    elif kind=='palm':
        for k in range(22):
            yaw=TAU*k*.382;L=R(1.6,2.3);a=R(.25,1.25);cu=R(1.6,2.5);n=26;x=z=0
            for i in range(n):
                t=i/n;x+=math.cos(a)*L/n;z+=math.sin(a)*L/n;a-=cu/n
                if t>.08:
                    l=.5*math.sin(math.pi*min(1,t*.85+.13))**.7
                    for s in(-1,1):b=Vector((0,x,z));b.rotate(Euler((0,0,yaw)));blade(l,.017,.9,b,yaw+s*(1.2-t*.5),a*.3-.25,4,.1)
    elif kind=='grass':
        for k in range(46):b=Vector((R(-.09,.09),R(-.09,.09),0));blade(R(.18,.42),.006,R(.6,1.8),b,R(0,TAU),R(1.0,1.5),4,.1)
    elif kind=='bush':
        for k in range(620):
            d=Vector((rnd.gauss(0,1),rnd.gauss(0,1),abs(rnd.gauss(0,1)))).normalized();r=R(.62,1)*(1+.18*noise.noise(d*2.4));b=d*r*.5;blade(R(.07,.12),.022,.8,b,math.atan2(-d.x,d.y)+R(-.9,.9),math.asin(max(-1,min(1,d.z)))*.6+R(-.4,.5),3,.2)
    elif kind=='crown':
        for k in range(1900):
            d=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized();c=Vector((R(-.55,.55),R(-.55,.55),R(-.3,.45)));b=c+d*R(.35,.62);blade(R(.07,.13),.027,.7,b,R(0,TAU),R(-.6,.7),3,.15)
    elif kind=='vine':
        for k in range(7):
            x0=R(-.25,.25);y0=R(-.1,.1);L=R(.7,1.9);n=int(L*22)
            for i in range(n):t=i/n;b=Vector((x0+math.sin(t*9+k)*.03,y0+math.cos(t*7+k)*.03,-t*L));blade(R(.05,.08),.022,.6,b,R(0,TAU),R(-1.1,.1),3,.2)
    elif kind=='flower':
        for k in range(26):
            b=Vector((R(-.2,.2),R(-.2,.2),R(.2,.48)));n=6;tilt=R(-.3,.3)
            for j in range(n):blade(.055,.020,.9,b,TAU*j/n+tilt,.7,3,.2)
    me=mesh(v,f,kind,True);MESH[kind]=me;return me
GREEN=[('#3f7d34','#7fae3f'),('#2f6b3a','#5f9a45'),('#5c9440','#a4c455')]
def plant(kind,loc,sc=1,g=None,rot=None):
    i=rnd.randrange(3) if g is None else g;a,b=GREEN[i];me=leafmesh(kind);o=bpy.data.objects.new(kind,me)
    if not me.materials:me.materials.append(leafmat('leaf0',*GREEN[0]))
    o.material_slots[0].link='OBJECT';o.material_slots[0].material=leafmat(f'leaf{i}',a,b);return link(o,loc,(0,0,R(0,TAU)) if rot is None else rot,sc*R(.88,1.14))
def flowers(loc,col,sc=1):
    me=leafmesh('flower');o=bpy.data.objects.new('fl',me)
    if not me.materials:me.materials.append(leafmat('petal0','#ff7ab0'))
    o.material_slots[0].link='OBJECT';o.material_slots[0].material=leafmat('petal'+col,col,None,.35);link(o,loc,(0,0,R(0,TAU)),sc);plant('grass',loc,sc*1.05)
def tree(loc,h=3.4,cr=1.5,g=None,trunk='#8a6a4d'):
    tm=mat('trunk'+trunk,trunk,.85,bump=(30,.5));x,y,z=loc;b=R(-.15,.15);pts=[(x+b*math.sin(t*2.2),y,z+h*t) for t in[i/8 for i in range(9)]];tube(pts,.06*h/3.4,tm)
    for k in range(6):a=TAU*k/6+R(-.4,.4);l=cr*R(.4,.75);p=pts[6];tube([p,(p[0]+math.cos(a)*l*.5,p[1]+math.sin(a)*l*.5,p[2]+h*.10),(p[0]+math.cos(a)*l,p[1]+math.sin(a)*l,p[2]+h*.19)],.022*h/3.4,tm)
    for k in range(9):a=TAU*k/9;r=cr*R(.1,.62);plant('crown',(x+math.cos(a)*r,y+math.sin(a)*r,z+h+R(-.05,.75)*cr*.7),cr*R(.62,.85),g)
def pot(loc,r,h,m):
    cyl(r*.8,h,m,(loc[0],loc[1],loc[2]+h/2),r2=r);cyl(r*.9,.02,mat('soil','#4a382b',.95),(loc[0],loc[1],loc[2]+h-.02))
# clothes
CLO=['#ff5d73','#ffb03b','#2ec4b6','#3d7bff','#f7f4ea','#9b5de5','#ff8fab','#1f2a44','#7bd389','#ffd166','#e4572e','#c9b79c']
def garment(kind,loc,col,rot=0,sc=1):
    k='g_'+kind
    if k not in MESH:
        v,f=[],[];nu,nv=22,18
        for side in(-1,1):
            o=len(v)
            for j in range(nv+1):
                t=j/nv
                for i in range(nu+1):
                    s=i/nu*2-1
                    if kind=='coat':w=.215+.06*t+(.0 if t>.06 else -.06*(1-t/.06));L=1.08
                    elif kind=='dress':w=.17+(.14*max(0,t-.35)/.65);L=1.15
                    elif kind=='pants':w=.17+.02*t;L=1.0
                    else:w=.215+(.012*t);L=.66
                    x=s*w;z=-t*L-(abs(s)**1.6*.075 if t<.5 and kind!='pants' else 0)*(1-t*2 if t<.5 else 0);d=.035*math.cos(s*math.pi/2)**.6+.010*math.sin(s*17+t*3)*(t**.6);v.append((x,side*d,z))
            for j in range(nv):
                for i in range(nu):
                    if kind=='pants' and j>5 and i in(nu//2-1,nu//2):continue
                    a=o+j*(nu+1)+i;f.append((a,a+1,a+nu+2,a+nu+1) if side>0 else (a,a+nu+1,a+nu+2,a+1))
        if kind in('coat','shirt'):
            for side in(-1,1):
                o=len(v);n=10;m=8;L=.56 if kind=='coat' else .2 if rnd.random()<.0 else .5
                for j in range(n+1):
                    t=j/n
                    for i in range(m):a=TAU*i/m;v.append((side*(.205+.045*t)+math.cos(a)*.045,math.sin(a)*.045,-.055-t*L))
                for j in range(n):
                    for i in range(m):a=o+j*m+i;b=o+j*m+(i+1)%m;f.append((a,b,b+m,a+m))
        MESH[k]=mesh(v,f,k,True)
    me=MESH[k];o=bpy.data.objects.new(k,me);m=mat('cloth'+col,col,.85,sheen=.4,bump=(240,.12))
    if not me.materials:me.materials.append(m)
    o.material_slots[0].link='OBJECT';o.material_slots[0].material=m;link(o,loc,(0,0,rot),sc);hm=mat('hang','#d9b98a',.4)
    x,y,z=loc;d=(math.cos(rot),math.sin(rot));tube([(x-d[0]*.19*sc,y-d[1]*.19*sc,z-.055*sc),(x,y,z+.02),(x+d[0]*.19*sc,y+d[1]*.19*sc,z-.055*sc)],.008,hm);tube([(x,y,z+.02),(x,y,z+.09)],.003,mat('gold','#e2b45f',.22,1));return o
def shoe(loc,col,rot=0):
    if 'shoe' not in MESH:
        v,f=[],[];n=20;m=12
        for j in range(n+1):
            t=j/n;w=.040+.010*math.sin(t*3.1)-.018*max(0,t-.8)/.2;h=.095*(1-max(0,t-.28)*.95) if t>.28 else .095;y=t*.27
            for i in range(m):a=TAU*i/m;v.append((math.cos(a)*w,y,max(0,math.sin(a)*h*.5+h*.5)))
        for j in range(n):
            for i in range(m):a=j*m+i;b=j*m+(i+1)%m;f.append((a,b,b+m,a+m))
        f.append(tuple(range(m)));f.append(tuple(range(n*m,n*m+m))[::-1]);MESH['shoe']=mesh(v,f,'shoe',True)
    for s in(-1,1):ob(MESH['shoe'],mat('shoe'+col,col,.45),(loc[0]+math.cos(rot)*s*.055,loc[1]+math.sin(rot)*s*.055,loc[2]),(0,0,rot))
# light, sky, camera
def sky(sun_el=42,sun_az=120,strength=.16,cloud=.55,tint='#ffffff',sunsize=1.2,sunpow=1.,haze=0.,glow=None):
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;t=w.node_tree;N=t.nodes.new;L=t.links.new;t.nodes.clear();o=N('ShaderNodeOutputWorld');b=N('ShaderNodeBackground');b.inputs[1].default_value=strength;tc=N('ShaderNodeTexCoord');sk=N('ShaderNodeTexSky')
    for q in('MULTIPLE_SCATTERING','NISHITA','SINGLE_SCATTERING'):
        try:sk.sky_type=q;break
        except Exception:pass
    sk.sun_disc=False;sk.sun_elevation=math.radians(sun_el);sk.sun_rotation=math.radians(sun_az)
    n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.1;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.56;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,2.6);L(tc.outputs['Generated'],mp.inputs[0]);L(mp.outputs[0],n.inputs['Vector']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.50;r.inputs[2].default_value=.72;r.inputs[4].default_value=cloud;L(n.outputs[0],r.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(r.outputs[0],mx.inputs['Factor']);L(sk.outputs[0],mx.inputs[6]);c=lin(tint);mx.inputs[7].default_value=(c[0]*7,c[1]*7,c[2]*7.2,1);L(mx.outputs[2],b.inputs[0]);L(b.outputs[0],o.inputs[0])
    if glow:
        # evening: warm near the horizon, pink and soft blue above
        sp=N('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sp.inputs[0]);cr=N('ShaderNodeValToRGB');L(sp.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.0;e[0].color=(*[x*glow[3] for x in lin(glow[0])],1);e[1].position=.62;e[1].color=(*[x*glow[3] for x in lin(glow[2])],1);q=e.new(.22);q.color=(*[x*glow[3] for x in lin(glow[1])],1);m2=N('ShaderNodeMix');m2.data_type='RGBA';L(r.outputs[0],m2.inputs['Factor']);L(cr.outputs[0],m2.inputs[6]);m2.inputs[7].default_value=(*[x*glow[3]*1.15 for x in lin(tint)],1);L(m2.outputs[2],b.inputs[0]);b.inputs[1].default_value=1
    l=bpy.data.lights.new('sun','SUN');l.energy=4.2*sunpow;l.angle=math.radians(sunsize);l.color=(1,.93,.82) if sun_el>25 else (1,.76,.52);so=bpy.data.objects.new('sun',l);a=math.radians(sun_az);e=math.radians(sun_el);d=Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)));so.rotation_euler=d.to_track_quat('Z','Y').to_euler();bpy.context.collection.objects.link(so);s['sund']=list(d);s['sunc']=[x*l.energy for x in l.color];return so
def plainworld(c1,c2,k=1):
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;t=w.node_tree;N=t.nodes.new;L=t.links.new;t.nodes.clear();o=N('ShaderNodeOutputWorld');b=N('ShaderNodeBackground');b.inputs[1].default_value=k;tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sp.inputs[0]);r=N('ShaderNodeMapRange');r.inputs[1].default_value=-.2;r.inputs[2].default_value=.8;L(sp.outputs[2],r.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(r.outputs[0],mx.inputs['Factor']);mx.inputs[6].default_value=(*lin(c1),1);mx.inputs[7].default_value=(*lin(c2),1);L(mx.outputs[2],b.inputs[0]);L(b.outputs[0],o.inputs[0])
def area(loc,to,sx,sy,col,pw,spread=None):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=lin(col) if isinstance(col,str) else col;l.energy=pw
    if spread:l.spread=math.radians(spread)
    o=bpy.data.objects.new('a',l);o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return link(o,loc,o.rotation_euler)
def spot(loc,to,col,pw,ang=40,blend=.5,r=.15):
    l=bpy.data.lights.new('s','SPOT');l.color=lin(col);l.energy=pw;l.spot_size=math.radians(ang);l.spot_blend=blend;l.shadow_soft_size=r;o=bpy.data.objects.new('s',l);o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return link(o,loc,o.rotation_euler)
H0,YC,HC,DI=5.6,1.9,1.32,6.4
ASP=.62
def camera(res,fstop=1.1,h0=H0,yc=YC):
    s=bpy.context.scene;c=bpy.data.cameras.new('c');c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=36*DI/h0;c.shift_y=(yc-HC)/h0;c.dof.use_dof=fstop>0;c.dof.focus_distance=DI;c.dof.aperture_fstop=max(.2,fstop);c.clip_end=2000;o=bpy.data.objects.new('c',c);link(o,(0,-DI,HC),(math.pi/2,0,0));s.camera=o;s.render.resolution_x=int(res*ASP);s.render.resolution_y=res;s.render.resolution_percentage=100;return o
def setup(spp,exp=0.,look='Khronos PBR Neutral'):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.max_bounces=7;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=5;c.transparent_max_bounces=12;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=6;c.blur_glossy=1;s.render.use_persistent_data=True;s.view_settings.view_transform=look;s.view_settings.exposure=exp;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
