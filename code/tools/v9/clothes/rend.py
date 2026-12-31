# pictures of meshes for looking at them (Cycles)
import bpy,numpy as np,math,os
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mesh(name,v,f,col=(.8,.8,.8),rough=.6,smooth=True,sheen=0,double=True):
    m=bpy.data.meshes.new(name);v=np.asarray(v);vv=np.stack([v[:,0],-v[:,2],v[:,1]],1);ff=[]
    for q in np.asarray(f).tolist():
        o=[]
        for i in q:
            if i not in o:o.append(i)
        if len(o)>2:ff.append(o)
    m.from_pydata(vv.tolist(),[],ff);m.update()
    if smooth:m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    o=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(o)
    mt=bpy.data.materials.new(name);mt.use_nodes=True;b=mt.node_tree.nodes.get('Principled BSDF')
    if b is None:
        mt.node_tree.nodes.clear();b=mt.node_tree.nodes.new('ShaderNodeBsdfPrincipled');u=mt.node_tree.nodes.new('ShaderNodeOutputMaterial');mt.node_tree.links.new(b.outputs[0],u.inputs[0])
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    m.materials.append(mt);return o
def shot(path,eye,at,w=500,h=900,fov=28,spp=24,lights=1.0,bg=.55):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=False;s.render.resolution_x=w;s.render.resolution_y=h;s.render.threads_mode='FIXED';s.render.threads=2
    try:s.cycles.use_denoising=True
    except Exception:pass
    s.view_settings.view_transform='Standard'
    if not s.world:s.world=bpy.data.worlds.new('w')
    s.world.use_nodes=True;n=s.world.node_tree.nodes.get('Background')
    if n is None:
        n=s.world.node_tree.nodes.new('ShaderNodeBackground');u=s.world.node_tree.nodes.new('ShaderNodeOutputWorld');s.world.node_tree.links.new(n.outputs[0],u.inputs[0])
    n.inputs[0].default_value=(bg,bg,bg*1.05,1);n.inputs[1].default_value=.7
    for o in list(bpy.data.objects):
        if o.type in('LIGHT','CAMERA'):bpy.data.objects.remove(o)
    def area(p,e,sz,tg):
        l=bpy.data.lights.new('l','AREA');l.energy=e*lights;l.size=sz;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=(p[0],-p[2],p[1]);look(o,tg)
    from mathutils import Vector
    def look(o,t):
        d=Vector((t[0],-t[2],t[1]))-o.location;o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    area((-1.6,2.6,2.2),70,1.2,at);area((2.2,1.6,1.2),18,1.6,at);area((.6,2.4,-2.2),40,1.0,at)
    c=bpy.data.cameras.new('c');c.angle=math.radians(fov);c.clip_start=.01;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=(eye[0],-eye[2],eye[1]);look(o,at);s.camera=o
    s.render.filepath=path;bpy.ops.render.render(write_still=True)

PAL=[(.75,.76,.80),(.55,.65,.85),(.85,.45,.35),(.9,.75,.35),(.5,.75,.5),(.7,.5,.8),(.3,.3,.35),(.9,.9,.9)]
def parts(G,rough=.85,pal=PAL):
    f=G.w[G.F];pt=np.array([p.part for p in G.pieces])[G.PI[G.F[:,0]]]
    for k in np.unique(pt):
        q=f[pt==k];u,i=np.unique(q,return_inverse=True);mesh('p%d'%k,G.x[u],i.reshape(-1,3),pal[k%len(pal)],rough)
def sheet(out,G,v,f,cams=None,w=560,h=760,y=1.12,spp=16,rough=.85,pal=PAL):
    from PIL import Image
    clear();mesh('b',v,f,(.62,.42,.33),.5);parts(G,rough,pal);ims=[]
    for i,(e,a) in enumerate(cams or [((0,y+.05,3.0),(0,y,0)),((2.0,y+.15,2.1),(0,y,0)),((-1.2,y+.15,-2.8),(0,y,0)),((.5,y+.42,1.35),(.02,y+.18,0))]):
        shot(f'/tmp/_s{os.getpid()}_{i}.png',e,a,w,h,24,spp);ims.append(Image.open(f'/tmp/_s{os.getpid()}_{i}.png').convert('RGB'))
    s=Image.new('RGB',(len(ims)*(w+4),h))
    for i,m in enumerate(ims):s.paste(m,(i*(w+4),0))
    s.save(out)
