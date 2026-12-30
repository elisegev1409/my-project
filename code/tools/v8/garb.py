# models the kinds of clothes that no photo we may use shows: robe, gown, tunic, poncho, cloth, sash, turban, beads, sandals, bag, belt, folded fabric.
# real cloth simulation, then three pictures of each: light and shadow, where on the fabric you are, and which fabric (1 or 2)
# usage: garb.py out_dir name...   (Q=samples)
import bpy,sys,os,math,random
import numpy as np
from mathutils import Vector,Matrix
from mathutils.geometry import delaunay_2d_cdt
OUT=sys.argv[1];WANT=sys.argv[2:];Q=int(os.environ.get('Q','48'));W,H=480,576
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=Q;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.resolution_x=W;s.render.resolution_y=H;s.render.film_transparent=True;s.gravity=(0,0,-9.8);s.view_settings.view_transform='Raw';s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32';s.render.image_settings.color_mode='RGBA';return s
def inside(p,P):
    x,y=p;c=False;n=len(P);j=n-1
    for i in range(n):
        a,b=P[i],P[j]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:c=not c
        j=i
    return c
def dist(p,P,closed=True):
    m=9e9
    for i in range(len(P) if closed else len(P)-1):
        a=P[i];b=P[(i+1)%len(P)];dx,dy=b[0]-a[0],b[1]-a[1];l=dx*dx+dy*dy or 1e-9;t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/l));m=min(m,math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy))
    return m
def curve(pts,n=10):
    # smooth line through points; a point with a third value 1 is a sharp corner
    o=[];N=len(pts)
    for i in range(N):
        p0,p1,p2,p3=pts[(i-1)%N],pts[i],pts[(i+1)%N],pts[(i+2)%N];s1=len(p1)>2;s2=len(p2)>2
        m1=(0,0) if s1 else ((p2[0]-p0[0])*.5,(p2[1]-p0[1])*.5);m2=(0,0) if s2 else ((p3[0]-p1[0])*.5,(p3[1]-p1[1])*.5)
        if s1:m1=((p2[0]-p1[0])*.9-m2[0]*.0,(p2[1]-p1[1])*.9)
        if s2:m2=((p2[0]-p1[0])*.9,(p2[1]-p1[1])*.9)
        for k in range(n):
            t=k/n;a=2*t**3-3*t*t+1;b=t**3-2*t*t+t;c=-2*t**3+3*t*t;d=t**3-t*t;o.append((a*p1[0]+b*m1[0]+c*p2[0]+d*m2[0],a*p1[1]+b*m1[1]+c*p2[1]+d*m2[1]))
    return o
def resample(P,h,closed=True):
    o=[];N=len(P)
    for i in range(N if closed else N-1):
        a,b=P[i],P[(i+1)%N];l=math.hypot(b[0]-a[0],b[1]-a[1]);n=max(1,round(l/h))
        for k in range(n):o.append((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n))
    return o
def fill(P,h=.012):
    # triangles inside an outline (meters)
    B=resample(P,h);xs=[p[0] for p in B];ys=[p[1] for p in B];V=[Vector(p) for p in B];n=len(B);r=random.Random(1);y=min(ys);k=0
    while y<max(ys):
        x=min(xs)+(h/2 if k%2 else 0)
        while x<max(xs):
            p=(x+r.uniform(-.1,.1)*h,y+r.uniform(-.1,.1)*h)
            if inside(p,B) and dist(p,B)>h*.55:V.append(Vector(p))
            x+=h
        y+=h*.866;k+=1
    v,e,f,*_=delaunay_2d_cdt(V,[(i,(i+1)%n) for i in range(n)],[],1,1e-6);return [(a.x,a.y) for a in v],f,B
def mesh(name,v,f,uv=None,mat=0,smooth=True):
    m=bpy.data.meshes.new(name);m.from_pydata(v,[],f);m.update();o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o)
    l=m.uv_layers.new(name='u')
    for q in m.loops:l.data[q.index].uv=(uv[q.vertex_index] if uv else (v[q.vertex_index][0],v[q.vertex_index][1]))
    for p in m.polygons:p.use_smooth=smooth
    o['fab']=mat;return o
def noise(x,y,s):
    return math.sin(x*7.1*s+1.3)*math.sin(y*5.3*s+.7)+.6*math.sin(x*13.7*s+y*9.1*s+2.1)+.4*math.sin(y*17.3*s-x*11.9*s)
def fbm(x,y,seed):
    r=np.random.RandomState(seed);G=r.rand(64,64);o=np.zeros_like(x);a=1;t=0
    for k in range(4):
        X=x*2**k+k*7.3;Y=y*2**k+k*3.1;i=np.floor(X).astype(int);j=np.floor(Y).astype(int);u=X-i;v=Y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);g=lambda a,b:G[a%64,b%64];o+=a*((g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v-.5);t+=a;a*=.5
    return o/t
def relax(o,Rst,free,steps=150,it=10,bend=.10,grav=(0,0,-1.2),amp=.02,fk=(9,1.6),seed=2,floor=True,dt=1/60,damp=.985):
    # the cloth itself: every thread wants its own length, the fabric does not like to bend, and there is a table under it
    m=o.data;n=len(m.vertices);X=np.empty(n*3,'float32');m.vertices.foreach_get('co',X);X=X.reshape(-1,3).astype('float64');T=[tuple(q.vertices) for q in m.polygons];E={};
    for f in T:
        for k in range(len(f)):
            a,b=f[k],f[(k+1)%len(f)];E.setdefault((min(a,b),max(a,b)),[]).append(f)
        if len(f)==4:E.setdefault((min(f[0],f[2]),max(f[0],f[2])),[]);E.setdefault((min(f[1],f[3]),max(f[1],f[3])),[])
    B={}
    for (a,b),q in E.items():
        if len(q)==2:
            c=[v for v in q[0] if v not in(a,b)];d=[v for v in q[1] if v not in(a,b)]
            if len(q[0])==3:B[(c[0],d[0])]=1
    if len(T[0])==4:
        N=[[] for _ in range(n)]
        for f in T:pass
    A=np.array(list(E.keys()));L=np.linalg.norm(Rst[A[:,0]]-Rst[A[:,1]],axis=1);K=np.ones(len(A))
    if B:
        C=np.array(list(B.keys()));A=np.concatenate([A,C]);L=np.concatenate([L,np.linalg.norm(Rst[C[:,0]]-Rst[C[:,1]],axis=1)]);K=np.concatenate([K,np.full(len(C),bend)])
    if o.get('row'):
        c=o['row'];I=np.arange(n).reshape(-1,c);C=np.concatenate([np.stack([I[:,:-2].ravel(),I[:,2:].ravel()],1),np.stack([I[:-2].ravel(),I[2:].ravel()],1),np.stack([I[:,:-4].ravel(),I[:,4:].ravel()],1)]);A=np.concatenate([A,C]);L=np.concatenate([L,np.linalg.norm(Rst[C[:,0]]-Rst[C[:,1]],axis=1)]);K=np.concatenate([K,np.full(len(C),bend)])
    w=free.astype('float64');wa,wb=w[A[:,0]],w[A[:,1]];ws=np.maximum(wa+wb,1e-9);val=np.bincount(A[:,0],K,n)+np.bincount(A[:,1],K,n);val=np.maximum(val*.36,1)
    if callable(amp):X[:,2]+=np.array([amp(a,b) for a,b in X[:,:2]])*w*(1+1.1*fbm(X[:,0]*5+2,X[:,1]*2.2,seed))
    elif amp:X[:,2]+=np.maximum(0,.25+fbm(X[:,0]*fk[0]+3,X[:,1]*fk[1]+5,seed)*2.2)*amp*w
    V=np.zeros_like(X);g=np.array(grav)
    for s_ in range(steps):
        P=X.copy();V=V*damp+g*dt*w[:,None];X=X+V*dt
        for _ in range(it):
            d=X[A[:,0]]-X[A[:,1]];l=np.sqrt((d*d).sum(1))+1e-9;c=((l-L)/l/ws*K)[:,None]*d
            for k in range(3):X[:,k]+=(np.bincount(A[:,1],c[:,k]*wb,n)-np.bincount(A[:,0],c[:,k]*wa,n))/val
            if floor:X[:,2]=np.maximum(X[:,2],.0005)
        V=(X-P)/dt
        v=np.linalg.norm(V,axis=1);V*=np.minimum(1,1.2/np.maximum(v,1e-6))[:,None]
    m.vertices.foreach_set('co',X.astype('float32').ravel());m.update();return X
def groove(o,lines,w=.006,d=.004):
    # sewn lines press into the fabric
    for v in o.data.vertices:
        p=(v.co.x,v.co.y);k=min(dist(p,L,False) for L in lines)
        if k<w*2.5:v.co.z-=d*math.exp(-(k/w)**2)-d*.5*math.exp(-((k-w*1.8)/w)**2)
def puff(o,P,h):
    # a hem has a soft edge
    for v in o.data.vertices:
        k=dist((v.co.x,v.co.y),P);v.co.z+=h*(1-math.exp(-k/.012))-h
def sub(o,n=1):
    m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=n
def solid(o,t):
    m=o.modifiers.new('t','SOLIDIFY');m.thickness=t;m.offset=-1
def flat(name,P,rest,free=(),lines=(),h=.0095,mat=0,bend=.10,amp=.020,fk=(9,1.6),steps=150,seed=2,uvk=1.):
    v,f,B=fill(P,h);o=mesh(name,[(x,y,.004) for x,y in v],f,[(x*uvk,y*uvk) for x,y in v],mat);D=np.array([dist(q,P) for q in v]);fr=D>h*.3
    for i in np.nonzero(~fr)[0]:
        if any(a(*v[i]) for a in free):fr[i]=True
    R=np.array([(*rest(x,y),0) for x,y in v]);X=relax(o,R,fr,steps,bend=bend,amp=amp,fk=fk,seed=seed)
    # the cloth is two layers thick, so it lies a little higher inside
    X[:,2]+=.011*(1-np.exp(-D/.014))+.012*(1-np.exp(-D/.10));o.data.vertices.foreach_set('co',X.astype('float32').ravel())
    if lines:groove(o,lines)
    sub(o);return o
def strip(name,L,w,z,mat=1,t=.004,uvk=1.):
    # a band that follows a line, lying on top. z: height or function
    L=resample(L,.012,False)+[L[-1]];v=[];f=[];uv=[];s=0
    for i,p in enumerate(L):
        a,b=L[max(0,i-1)],L[min(len(L)-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l
        if i:s+=math.hypot(p[0]-L[i-1][0],p[1]-L[i-1][1])
        for j in range(7):k=(j/6-.5);q=(p[0]+nx*w*k,p[1]+ny*w*k);v.append((q[0],q[1],(z(q[0],q[1]) if callable(z) else z)+t*.62*(1-abs(2*k)**9)+.0011*noise(q[0]*5,q[1]*5,1.3)*(1-abs(2*k)**4)));uv.append((k*w*uvk,s*uvk))
    for i in range(len(L)-1):
        for j in range(6):a=i*7+j;f.append((a,a+1,a+8,a+7))
    o=mesh(name,v,f,uv,mat);return o
def top(o):
    # how high the cloth lies at x,y
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg)
    def z(x,y):
        ok,p,n,i=e.ray_cast(Vector((x,y,1)),Vector((0,0,-1)));return p.z if ok else .006
    return z
def ball(p,r,mat,seg=14):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2+1,radius=r,location=p);o=bpy.context.object;o['fab']=mat;[setattr(q,'use_smooth',True) for q in o.data.polygons];return o
def tube(P,r,mat,close=False,name='t',flatk=1.):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=5;s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_cyclic_u=close;s.use_endpoint_u=not close;s.order_u=4
    for i,p in enumerate(P):s.points[i].co=(*p,1)
    c.resolution_u=6;o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);bpy.context.view_layer.objects.active=o;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.ops.object.convert(target='MESH');o=bpy.context.object;o['fab']=mat;[setattr(q,'use_smooth',True) for q in o.data.polygons];return o
# ---------------------------------------------------------------- pictures
def shoot(name,cam,ortho,sheen=0,gloss=0):
    s=bpy.context.scene;c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);s.camera=co;p,t=cam;co.location=p;d=Vector(t)-Vector(p);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();c.clip_end=50
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    else:c.lens=70
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.20
    q=Matrix.Identity(3) if ortho and abs(d.x)<1e-3 and abs(d.y)<1e-3 else co.rotation_euler.to_matrix()
    for v,e,sz in((( -1.75,1.35,.95),128,.55),((1.9,-.2,1.5),20,1.6),((-.1,.6,2.6),26,1.8)):
        l=bpy.data.lights.new('l','AREA');l.energy=e*.62;l.size=sz;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=Vector(t)+q@Vector(v);o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
    objs=[o for o in bpy.data.objects if o.type=='MESH' and not o.get('tool')]
    def mat(kind,fab):
        m=bpy.data.materials.new(kind+str(fab));m.use_nodes=True;m.use_backface_culling=False;n=m.node_tree;n.nodes.clear();out=n.nodes.new('ShaderNodeOutputMaterial')
        if kind=='s':
            b=n.nodes.new('ShaderNodeBsdfPrincipled');b.inputs['Base Color'].default_value=(.62,.62,.62,1);b.inputs['Roughness'].default_value=.32 if gloss else .86;b.inputs['Specular IOR Level'].default_value=.5 if gloss else .22
            if sheen:b.inputs['Sheen Weight'].default_value=.35;b.inputs['Roughness'].default_value=.42
            n.links.new(b.outputs[0],out.inputs[0])
        else:
            e=n.nodes.new('ShaderNodeEmission');n.links.new(e.outputs[0],out.inputs[0])
            if kind=='u':
                u=n.nodes.new('ShaderNodeUVMap');u.uv_map='u';x=n.nodes.new('ShaderNodeSeparateXYZ');k=n.nodes.new('ShaderNodeCombineXYZ');n.links.new(u.outputs[0],x.inputs[0]);n.links.new(x.outputs[0],k.inputs[0]);n.links.new(x.outputs[1],k.inputs[1]);k.inputs[2].default_value=fab;n.links.new(k.outputs[0],e.inputs[0])
        return m
    def go(kind,sm,den):
        M={}
        for o in objs:
            f=o.get('fab',0);o.data.materials.clear();o.data.materials.append(M.setdefault(f,mat(kind,f)))
            if not o.data.uv_layers:
                l=o.data.uv_layers.new(name='u')
            elif 'u' not in o.data.uv_layers:o.data.uv_layers[0].name='u'
        s.cycles.samples=sm;s.cycles.use_denoising=den;s.render.filepath=f'/tmp/g_{name}_{kind}.exr';bpy.ops.render.render(write_still=True);im=bpy.data.images.load(s.render.filepath);im.colorspace_settings.name='Non-Color';a=np.empty(W*H*4,'float32');im.pixels.foreach_get(a);bpy.data.images.remove(im);return a.reshape(H,W,4)[::-1]
    a=go('s',Q,True);s.cycles.pixel_filter_type='BOX';s.cycles.filter_width=.01;u=go('u',1,False);np.savez_compressed(f'{OUT}/{name}.npz',s=a.astype('float32'),u=u.astype('float32'));print(name,'ok',a[...,3].mean(),flush=True)

# ---------------------------------------------------------------- the clothes
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def ribbon(P,rx,ry,mat,close=False,seg=12,name='r',up=None,uvk=1.):
    # a flat, soft band along a 3D line
    P=[Vector(p) for p in P];n=len(P);v=[];f=[];uv=[];s=0
    for i,p in enumerate(P):
        a=P[(i-1)%n] if close or i else P[0];b=P[(i+1)%n] if close or i<n-1 else P[-1];t=(b-a).normalized();u=Vector(up(p,i) if up else (0,0,1));u=(u-t*u.dot(t)).normalized();w=t.cross(u)
        if i:s+=(p-P[i-1]).length
        for k in range(seg):
            e=k/seg*2*math.pi;c,q=math.cos(e),math.sin(e);X=math.copysign(abs(c)**.75,c)*rx;Y=math.copysign(abs(q)**.9,q)*ry;v.append(tuple(p+w*X+u*Y));uv.append((X*uvk,s*uvk))
    m=n if close else n-1
    for i in range(m):
        for k in range(seg):a=i*seg+k;b=i*seg+(k+1)%seg;c=((i+1)%n)*seg+(k+1)%seg;d=((i+1)%n)*seg+k;f.append((a,b,c,d))
    if not close:f.append(tuple(range(seg))[::-1]);f.append(tuple((n-1)*seg+k for k in range(seg)))
    return mesh(name,v,f,uv,mat)
def rbox(c,sz,r,mat,rot=0,uvk=1.):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c);o=bpy.context.object;o.scale=sz;o.rotation_euler=(0,0,rot);bpy.ops.object.transform_apply(location=False,rotation=True,scale=True);m=o.modifiers.new('b','BEVEL');m.width=r;m.segments=6;o['fab']=mat
    for q in o.data.polygons:q.use_smooth=True
    l=o.data.uv_layers[0];l.name='u'
    for q in o.data.loops:p=o.data.vertices[q.vertex_index].co;l.data[q.index].uv=((p.x+p.y*.6)*uvk,(p.z+p.y*.8)*uvk)
    return o
def drape(name,w,h,wid,folds,pinw=1.,frames=70,mat=0,off=(0,0,0),seed=1,bottom=None,seg=(64,72),uv0=0):
    # a cloth that hangs from its upper edge, gathered: gravity points down the picture
    r=random.Random(seed);nx,ny=seg;v=[];uv=[];f=[];ph=[r.uniform(0,6.28) for _ in range(4)]
    for j in range(ny+1):
        t=j/ny;W0=wid(t)
        # how deep the folds must be so that no fabric is lost
        for i in range(nx+1):
            u=i/nx-.5;k=max(0,(w/W0)**2-1)**.5;amp=k*W0/(folds*2*math.pi)*1.25;z=amp*math.sin(u*folds*2*math.pi+ph[0]+.8*math.sin(u*5+ph[1])+t*.5)+amp*.35*math.sin(u*folds*3.7*math.pi+ph[2]);y=-t*h+(bottom(u) if bottom else 0)*t;v.append((u*W0+off[0],y+off[1],z+off[2]));uv.append((u*w+uv0,-t*h))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;f.append((a,a+nx+1,a+nx+2,a+1))
    o=mesh(name,v,f,uv,mat);o['row']=nx+1;fr=np.ones(len(v),bool);fr[:nx+1]=False;R=np.array([(q[0],q[1],0) for q in uv]);relax(o,R,fr,frames*3,it=22,bend=.12,grav=(0,-3.2,-.15),amp=0,floor=False,damp=.965);sub(o);return o
def fringe(o,L=.05,n=1,mat=1):
    # threads on the lower edge
    V=o.data.vertices;c=o['row'];N=len(V);r=random.Random(3);e=[V[N-c+i].co.copy() for i in range(c)]
    for i in range(0,c-1):
        for q in range(n+1):
            p=e[i].lerp(e[i+1],q/(n+1));d=Vector((r.uniform(-.012,.012),-L*r.uniform(.85,1.1),r.uniform(-.006,.006)));ribbon([p,p+d*.5+Vector((r.uniform(-.003,.003),0,0)),p+d],.0022,.0022,mat,seg=5)
TOP=((0,0,3),(0,0,0))
def robe():
    P=curve([(-.085,.665,1),(-.67,.60,1),(-.675,.15,1),(-.33,.13,1),(-.315,-.10),(-.34,-.72,1),(.34,-.72,1),(.315,-.10),(.33,.13,1),(.675,.15,1),(.67,.60,1),(.085,.665,1),(0,.63)])
    o=flat('b',P,lambda x,y:(x*(1.020+.030*sm(.1,-.7,y)),y*1.014+(.02*abs(x) if abs(x)>.33 else 0)),lines=[[(-.33,.13),(-.325,.63)],[(.33,.13),(.325,.63)],[(-.64,.14),(-.64,.61)],[(.64,.14),(.64,.61)]]);z=top(o)
    strip('c1',curve([(.082,.665,1),(.045,.52),(-.05,.33),(-.12,.16),(-.15,.06,1)],8)[:-8],.052,lambda x,y:z(x,y)+.002);strip('c2',[(.18,-.715),(.178,-.3),(.172,-.02)],.05,lambda x,y:z(x,y)+.002);strip('c3',curve([(-.082,.665,1),(-.045,.52),(.05,.33),(.13,.16),(.175,-.02,1)],8)[:-8],.052,lambda x,y:z(x,y)+.006)
    strip('n',curve([(-.085,.662,1),(0,.690),(.085,.662,1)],6)[:-6],.045,lambda x,y:.012);strip('s',[(-.318,.045),(-.1,.055),(.1,.055),(.318,.045)],.105,lambda x,y:max(z(x,y),.012)+.008,t=.007);strip('k',[(-.05,.056),(.05,.056)],.062,lambda x,y:max(z(x,y),.012)+.020,t=.010);shoot('robe',TOP,1.50,sheen=1)
def gown():
    P=curve([(-.105,.62,1),(-.175,.625,1),(-.275,.53),(-.262,.43,1),(-.172,.45,1),(-.150,.24,1),(-.27,.02),(-.47,-.68,1),(0,-.735),(.47,-.68,1),(.27,.02),(.150,.24,1),(.172,.45,1),(.262,.43,1),(.275,.53),(.175,.625,1),(.105,.62,1),(0,.505)])
    o=flat('b',P,lambda x,y:(x*(1.02+.46*sm(.235,.10,y)),y*1.006),free=[lambda x,y:y<-.60 and abs(x)<.45],lines=[[(-.15,.24),(.15,.24)],[(-.085,.52),(-.055,.24)],[(.085,.52),(.055,.24)],[(-.18,.62),(-.172,.45)],[(.18,.62),(.172,.45)]],amp=lambda x,y:.030*sm(.23,.02,y)*(.5+.5*math.sin(x/(.15+.32*sm(.24,-.7,y)*(1 if y<.24 else 0)+.02)*17+1.2*math.sin(x*9)))+.004*(noise(x,y,1.4)>.4),bend=.05,steps=170);z=top(o)
    strip('w',[(-.155,.235),(0,.228),(.155,.235)],.034,lambda x,y:max(z(x,y),.01)+.004,t=.005);strip('n',curve([(-.105,.62,1),(-.075,.53),(0,.502),(.075,.53),(.105,.62,1)],8)[:-8],.016,lambda x,y:max(z(x,y),.008)+.002)
    shoot('gown',TOP,1.52,sheen=1)
def kurta():
    P=curve([(-.082,.63,1),(-.21,.585),(-.565,.13,1),(-.465,.045,1),(-.255,.30,1),(-.262,-.05),(-.315,-.66,1),(.315,-.66,1),(.262,-.05),(.255,.30,1),(.465,.045,1),(.565,.13,1),(.21,.585),(.082,.63,1),(0,.60)])
    o=flat('b',P,lambda x,y:(x*(1.024+.035*sm(.2,-.6,y)),y*1.016+(.022*abs(x) if abs(x)>.25 else 0)),lines=[[(-.255,.30),(-.225,.575)],[(.255,.30),(.225,.575)],[(-.30,-.635),(.30,-.635)],[(-.544,.115),(-.452,.052)],[(.544,.115),(.452,.052)]]);z=top(o)
    strip('p',[(0,.585),(0,.44),(0,.27)],.052,lambda x,y:max(z(x,y),.01)+.002);strip('n',curve([(-.085,.632,1),(-.055,.592),(0,.578),(.055,.592),(.085,.632,1)],8)[:-8],.034,lambda x,y:max(z(x,y),.01)+.003);strip('b2',curve([(-.085,.632,1),(0,.652),(.085,.632,1)],8)[:-8],.030,.006)
    for y in(.53,.45,.37,.30):ball((0,y,max(z(0,y),.01)+.008),.0075,2)
    strip('c1',[(-.553,.122),(-.464,.052)],.030,lambda x,y:max(z(x,y),.01)+.002);strip('c2',[(.553,.122),(.464,.052)],.030,lambda x,y:max(z(x,y),.01)+.002);shoot('kurta',TOP,1.44)
def poncho():
    P=curve([(-.095,.47,1),(-.40,.42),(-.68,.24,1),(-.655,-.22,1),(-.33,-.42),(0,-.53,1),(.33,-.42),(.655,-.22,1),(.68,.24,1),(.40,.42),(.095,.47,1),(0,.27,1)])
    o=flat('b',P,lambda x,y:(x*(1.02+.06*sm(.3,-.4,y)),y*1.022),amp=.026,fk=(8,2.6),bend=.08);z=top(o);zz=lambda x,y:max(z(x,y),.008)+.0015
    for k,w in((.045,.030),(.105,.016),(.150,.050)):strip('s%d'%int(k*1000),curve([(-.655,-.22+k,1),(-.33,-.42+k),(0,-.53+k*1.1,1),(.33,-.42+k),(.655,-.22+k,1)],12)[:-12],w,zz,t=.0025)
    strip('n',[(-.095,.47),(-.045,.366),(0,.272)],.026,zz);strip('n2',[(.095,.47),(.045,.366),(0,.272)],.026,zz);r=random.Random(2);E=resample(curve([(-.655,-.22,1),(-.33,-.42),(0,-.53,1),(.33,-.42),(.655,-.22,1)],12)[:-12],.0105,False)
    for x,y in E:
        a=(r.uniform(-.008,.008),r.uniform(-.008,.008));ribbon([(x,y+.004,.010),(x+a[0]*.4,y-.030,.008),(x+a[0],y-.062*r.uniform(.85,1.1),.006)],.0028,.0024,1,seg=6)
    shoot('poncho',((0,-.03,3),(0,-.03,0)),1.62)
def wrap():
    # a big cloth over a rod: the front half hangs in folds, the back half looks out below
    b=drape('b',1.25,.94,lambda t:.60+.02*t,7,off=(.05,-.01,-.05),seg=(84,64),seed=8,uv0=.3);fringe(b,.05,1,1);o=drape('a',1.25,.90,lambda t:.62+.04*t,6,off=(-.02,0,.02),seg=(84,56),bottom=lambda u:-.06*math.cos(u*3.1)-.05*u,seed=5);fringe(o,.055,1,1)
    ribbon([(-.36+.72*i/20,.006,.0) for i in range(21)],.028,.030,0,seg=16,up=lambda p,i:(0,0,1));shoot('wrap',((0,-.52,3),(0,-.52,0)),1.30)
def scarf():
    a=drape('a',.42,.88,lambda t:.10+.13*t**.5,3.4,off=(-.045,0,0),seg=(30,66),seed=4);fringe(a,.06,1,0);b=drape('b',.42,.72,lambda t:.10+.12*t**.5,3.1,off=(.075,0,.05),seg=(30,54),seed=9,uv0=.5);fringe(b,.06,1,0);ribbon([(-.10+.2*i/11,.015+.012*math.sin(i/11*3.14),.03+.03*math.sin(i/11*3.14)) for i in range(12)],.03,.022,0,seg=14);shoot('scarf',((.01,-.47,3),(.01,-.47,0)),1.16,sheen=1)
def belt():
    L=[];n=150
    for i in range(n+1):t=i/n;a=-1.45+t*2*math.pi*2.42;r=.082-.017*t+.0;L.append((math.cos(a)*r,math.sin(a)*r,.019))
    L=[(L[0][0]-.055+.0*k,L[0][1]-.006,.019) for k in(0,)]+L;ribbon(L,.019,.0021,0,seg=14,up=lambda p,i:Vector((p[0],p[1],0)) if p[0] or p[1] else (0,1,0),uvk=1.)
    e=[(-.030,0),(-.030,.019),(-.022,.024),(.022,.024),(.030,.019),(.030,-.019),(.022,-.024),(-.022,-.024),(-.030,-.019)];x0,y0=L[1][0]-.012,L[1][1]-.007;ribbon([(x0+a,y0-.0+.002*0,.019+b) for a,b in e],.0032,.0032,2,close=True,seg=10,up=lambda p,i:(0,1,0));ribbon([(x0-.026,y0-.005,.019),(x0,y0-.007,.0195),(x0+.030,y0-.005,.020)],.0022,.0022,2,seg=8,up=lambda p,i:(0,1,0));shoot('belt',((.0,-.42,.30),(-.004,-.005,.012)),.24,gloss=1)
def turban():
    # wide soft bands, wound left over right, open below like on a head
    a,b,c=.100,.118,.100
    v=[];f=[];uv=[];nu,nv=64,22
    for j in range(nv+1):
        e=math.pi*.5*(1-j/nv*1.32)
        for i in range(nu):q=i/nu*2*math.pi;v.append((math.sin(q)*a*.99*math.cos(e),-math.cos(q)*b*.99*math.cos(e),c*.97*math.sin(e)));uv.append((q*.1,e*.1))
    for j in range(nv):
        for i in range(nu):f.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    mesh('in',v,f,uv,0)
    def band(h,tl,wd,th,rr,fold,ph=0):
        for q in range(fold):
            k=(q-(fold-1)/2)*wd/fold*1.02;P=[]
            for i in range(120):
                g=i/120*2*math.pi;z=h+k*(1+.25*math.cos(g))+tl*math.cos(g-ph);y=max(-.80,min(.965,z/c));r=(1-y*y)**.5;w=1+.012*math.sin(g*3+q+h*90)+.006*math.sin(g*7+q*2);P.append((math.sin(g)*(a*r+rr)*w,-math.cos(g)*(b*r+rr)*w,z+.0016*math.sin(g*5+q*1.7+h*70)))
            ribbon(P,wd/fold*.62,th,0,close=True,seg=14,up=lambda p,i:(p[0]/a/a,p[1]/b/b,p[2]/c/c*.9),uvk=1)
    H=[-.034,-.012,.010,.031,.050,.066]
    for i,h in enumerate(H):
        band(h,.021+.003*i,.031,.0085,.012+.0016*(len(H)-i),3,.30);band(h+.006,-.021-.003*i,.031,.0085,.017+.0016*(len(H)-i),3,-.30)
    band(.090,.004,.030,.008,.006,3);ball((0,-.150,.022),.011,2);ribbon([(math.cos(i/18*2*math.pi)*.017,-.149,.022+math.sin(i/18*2*math.pi)*.021) for i in range(18)],.0028,.0028,2,close=True,seg=8,up=lambda p,i:(0,1,0));shoot('turban',((.16,-1.1,.24),(0,0,.018)),.34,sheen=1)
def beads():
    R=random.Random(3)
    for j in range(6):
        r=.098+.024*j;rad=[.0085,.0105,.0085,.0125,.0085,.0110][j];n=int(r*math.radians(262)/(rad*2.02))
        for i in range(n+1):
            e=math.radians(-221+262*i/n);x,y=math.cos(e)*r,math.sin(e)*r*1.04;ball((x,y,rad),rad,[0,1,0,2,1,0][j],12)
    for i in range(9):
        e=math.radians(-90+(i-4)*11);r=.236;ball((math.cos(e)*r,math.sin(e)*r*1.04,.010),.0125,2,16)
    shoot('beads',((0,-.01,3),(0,-.01,0)),.60,gloss=1)
def sandals():
    F=[(.0,-.130),(.034,-.118),(.036,-.07),(.032,-.01),(.044,.055),(.045,.10),(.022,.135),(-.012,.138),(-.036,.105),(-.042,.055),(-.032,-.01),(-.034,-.07),(-.033,-.118)]
    for s,ox,oy,ro in((1,.062,.0,-.10),(-1,-.062,.012,.12)):
        P=curve([(x*s,y) for x,y in F],8);ca,sa=math.cos(ro),math.sin(ro);T=lambda p:(p[0]*ca-p[1]*sa+ox,p[0]*sa+p[1]*ca+oy,p[2])
        for z0,z1,k,m in((0,.013,1.03,1),(.013,.019,1.0,0)):
            n=len(P);v=[T((x*k,y*k,z0)) for x,y in P]+[T((x*k,y*k,z1)) for x,y in P];f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))];o=mesh('so',v,f,[(p[0],p[1]) for p in v],m,smooth=False);b=o.modifiers.new('b','BEVEL');b.width=.0022;b.segments=3;b.limit_method='ANGLE'
        def arc(y0,y1,h,w,m=0,xw=.046):ribbon([T((math.cos(math.pi*i/20)*xw*s,y0+(y1-y0)*i/20+.010*math.sin(math.pi*i/20),.012+math.sin(math.pi*i/20)*h)) for i in range(21)],w,.0022,m,seg=12,up=lambda p,i:T((math.cos(math.pi*i/20)*s,0,math.sin(math.pi*i/20)))if False else (math.cos(math.pi*i/20)*s,0,.05+math.sin(math.pi*i/20)))
        arc(.055,.075,.046,.0125);arc(.030,.040,.056,.0095);arc(-.035,-.030,.070,.0085,0,.038);ribbon([T((math.cos(math.radians(200+140*i/16))*.036*s,-.075+math.sin(math.radians(200+140*i/16))*.052,.052)) for i in range(17)],.0085,.002,0,seg=12,up=lambda p,i:(p[0]-ox,p[1]-oy+.07,0));ribbon([T((0,.115-.0*i,.017+.0*i)) if i==0 else T((0,.115-.035*i/4,.016+.052*math.sin(i/4*1.3))) for i in range(5)],.0065,.002,0,seg=10,up=lambda p,i:(0,1,.4));ball(T((.030*s,-.032,.062)),.0055,2)
    shoot('sandals',((.10,-.52,.62),(0,.0,.018)),.42,gloss=1)
def bag():
    rbox((0,0,.105),(.30,.105,.20),.022,0);rbox((0,-.055,.135),(.285,.010,.135),.0045,0);rbox((0,-.0625,.072),(.036,.008,.026),.003,2);ribbon([(math.cos(math.pi*i/28)*.095,0,.205+math.sin(math.pi*i/28)*.125) for i in range(29)],.0085,.0085,1,seg=14,up=lambda p,i:(0,1,0))
    for s in(-1,1):ribbon([(s*.095+math.cos(2*math.pi*i/20)*.013,0,.205+math.sin(2*math.pi*i/20)*.013) for i in range(20)],.0028,.0028,2,close=True,seg=8,up=lambda p,i:(0,1,0));rbox((s*.095,0,.196),(.030,.018,.012),.004,1)
    strip2=[(-.135+.27*i/40,-.0605,.075+.004) for i in range(41)];ribbon(strip2,.0011,.0011,1,seg=6);shoot('bag',((.42,-1.15,.36),(0,0,.150)),.50,gloss=1)
def fabric():
    r=random.Random(6)
    for k,(z0,w,d,m) in enumerate(((0,.36,.25,1),(.052,.35,.245,0),(.104,.34,.24,0))):
        L=[];n=4;th=.0125
        for i in range(n):
            s=1 if i%2==0 else -1;z=z0+th*(i+.5)
            for q in range(9):t=q/8;L.append((s*(-d/2+d*t)*(1-.0),z+.0015*math.sin(t*6+k+i)))
            if i<n-1:
                for q in range(1,6):e=-math.pi/2+math.pi*q/6;L.append((s*(d/2+math.cos(e)*th*.62),z+th/2+math.sin(e)*th/2))
        nx=26;v=[];uv=[];f=[];sl=0
        for i,(y,z) in enumerate(L):
            if i:sl+=math.hypot(y-L[i-1][0],z-L[i-1][1])
            for j in range(nx+1):u=j/nx-.5;zz=.0022*noise(u*2+k,y*3+i*.05,1.);v.append((u*w+.004*math.sin(y*20+k),y+.003*math.sin(u*9+k*2),z+zz*(1 if i>len(L)-11 else .35)));uv.append((u*w,sl))
        for i in range(len(L)-1):
            for j in range(nx):a=i*(nx+1)+j;f.append((a,a+1,a+nx+2,a+nx+1))
        o=mesh('l%d'%k,v,f,uv,m);solid(o,.0032);sub(o)
    shoot('fabric',((-.34,-.86,.66),(0,0,.066)),.50)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    for n in WANT:
        reset();globals()[n]()
