import bpy,glob,os,math,sys
from mathutils import Vector
R='/home/claude/microsoft/microsoft-rocketbox/Assets/'
def hexc(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return [x**2.2 for x in c]
def load(name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=sorted(f for f in glob.glob(f'{R}Avatars/Adults/{name}/Export/*.fbx') if 'facial' not in f.lower())[0])
    arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];me=[o for o in bpy.data.objects if o.type=='MESH']
    T=f'{R}Avatars/Adults/{name}/Textures/'
    for m in {s for o in me for s in o.data.materials}:
        k=m.name.split('.')[0].split('_')[-1]
        f=lambda t:(glob.glob(f'{T}*_{k}_{t}.tga')+[None])[0]
        m.use_nodes=True;n=m.node_tree;n.nodes.clear();N=n.nodes.new;L=n.links.new
        out=N('ShaderNodeOutputMaterial');b=N('ShaderNodeBsdfPrincipled');L(b.outputs[0],out.inputs[0])
        t=N('ShaderNodeTexImage');t.image=bpy.data.images.load(f('color'));L(t.outputs[0],b.inputs['Base Color'])
        b.inputs['IOR'].default_value=1.45
        if f('normal'):
            nt=N('ShaderNodeTexImage');nt.image=bpy.data.images.load(f('normal'));nt.image.colorspace_settings.name='Non-Color'
            nm=N('ShaderNodeNormalMap');nm.inputs[0].default_value=1.0;L(nt.outputs[0],nm.inputs[1]);L(nm.outputs[0],b.inputs['Normal'])
        if f('specular'):
            s=N('ShaderNodeTexImage');s.image=bpy.data.images.load(f('specular'));s.image.colorspace_settings.name='Non-Color'
            r=N('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=.6;r.inputs[3].default_value=.82 if k=='body' else .62;r.inputs[4].default_value=.42 if k=='body' else .34;L(s.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Roughness'])
        else:b.inputs['Roughness'].default_value=.55
        if k=='head':
            b.subsurface_method='RANDOM_WALK_SKIN' if hasattr(b,'subsurface_method') else None
            b.inputs['Subsurface Weight'].default_value=.55;b.inputs['Subsurface Radius'].default_value=(1,.35,.18);b.inputs['Subsurface Scale'].default_value=.006
        if k=='body':b.inputs['Sheen Weight'].default_value=.12;b.inputs['Sheen Roughness'].default_value=.4
        if k=='opacity':L(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.62
        t.image.alpha_mode='STRAIGHT' if k=='opacity' else 'NONE'
    return arm,me
def pose(arm,anim,frame):
    o0=set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=f'{R}Animations/all_animations_max_motextr_static/{anim}.max.fbx')
    A=[o for o in set(bpy.data.objects)-o0 if o.type=='ARMATURE'][0]
    for b in arm.pose.bones:
        if b.name in A.pose.bones and b.name!='Bip01 Footsteps':
            face=b.parent and any(q.name=='Bip01 Head' for q in b.parent_recursive)
            if face:continue
            c=b.constraints.new('COPY_ROTATION');c.target=A;c.subtarget=b.name
            if b.name=='Bip01 Pelvis':
                c=b.constraints.new('COPY_LOCATION');c.target=A;c.subtarget=b.name
    A.hide_render=True
    bpy.context.scene.frame_set(frame);return A
def area(loc,to,size,sizey,color,power):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=size;l.size_y=sizey;l.color=color;l.energy=power
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def lights(p,key=1):
    c=[hexc(x) for x in p]
    area((1.5,-2.2,2.3),(0,0,1.25),.9,1.4,(1,.93,.86),58*key)
    area((-1.6,-2.2,1.2),(0,0,1.1),.8,1.6,(.86,.92,1),9*key)
    area((-1.35,.9,1.4),(0,0,1.15),.16,2.3,c[0],120)
    area((1.35,.9,1.4),(0,0,1.15),.16,2.3,c[1],120)
    area((0,1.2,2.9),(0,0,1.6),1.4,.16,c[2],70)
    area((-1.7,-.5,.4),(0,0,.7),.12,1.2,c[1],26)
    area((1.7,-.4,.5),(0,0,.7),.12,1.2,c[0],26)
def cam(w,h,loc=(0,-4.6,1.12),to=(0,0,.93),lens=74):
    s=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.camera=o
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100
def setup(spp):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03
    s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=64;s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.35
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.05,.07,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
def go(path):
    bpy.context.scene.render.filepath=path;bpy.ops.render.render(write_still=True)
