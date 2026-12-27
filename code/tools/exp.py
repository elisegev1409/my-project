from rb import *
import numpy as np, json
from PIL import Image,ImageDraw,ImageFilter
import colorsys
META={}
for key,n,a in (('m1','Male_Adult_06','m_idle_breathe_01'),('m2','Male_Adult_12','m_idle_neutral_03'),('f1','Female_Adult_17','f_idle_breathe_01'),('f2','Female_Adult_11','f_idle_neutral_03')):
    arm,me=load(n);o=me[0];m=o.data
    T=f'{R}Avatars/Adults/{n}/Textures/'
    bi=[i for i,x in enumerate(m.materials) if 'body' in x.name][0]
    names=[g.name for g in o.vertex_groups];dom=[]
    for v in m.vertices:
        g=max(v.groups,key=lambda g:g.weight) if v.groups else None;dom.append(names[g.group] if g else '')
    W=np.array([o.matrix_world@v.co for v in m.vertices]);uv=m.uv_layers[0].data
    m.calc_loop_triangles();tris=[t for t in m.loop_triangles if t.material_index==bi]
    # uv islands
    par={}
    def fd(x):
        while par.setdefault(x,x)!=x:par[x]=par[par[x]];x=par[x]
        return x
    kf=lambda l:(round(uv[l].uv[0],4),round(uv[l].uv[1],4))
    for t in tris:
        k=[kf(l) for l in t.loops];r=fd(k[0]);par[fd(k[1])]=r;par[fd(k[2])]=r
    isl={}
    for t in tris:isl.setdefault(fd(kf(t.loops[0])),[]).append(t)
    S=1024;mt=Image.new('L',(S,S));mb=Image.new('L',(S,S));dt,db=ImageDraw.Draw(mt),ImageDraw.Draw(mb)
    for k,ts in isl.items():
        c={'t':0,'b':0,'x':0}
        for t in ts:
            for v in t.vertices:
                d=dom[v];c['x' if ('Hand' in d or 'Finger' in d or 'Foot' in d or 'Toe' in d or 'Head' in d) else 'b' if ('Thigh' in d or 'Calf' in d) else 't']+=t.area
        w=max(c,key=c.get)
        if sum(c.values())<.035:w='x'
        if key=='f2':w='t' if c['t']>c['b'] and c['t']>c['x'] else 'x'
        for t in ts:
            p=[(uv[l].uv[0]*S,(1-uv[l].uv[1])*S) for l in t.loops];z=np.mean([W[v][2] for v in t.vertices])
            if w=='t':
                (db if key=='f2' and (p[0][1]<190 or p[0][1]>845) else dt).polygon(p,fill=255)
            elif w=='b':db.polygon(p,fill=255)
    col=Image.open(glob.glob(T+'*_body_color.tga')[0]).convert('RGB').resize((S,S),Image.LANCZOS);A=np.asarray(col).astype(float)/255
    hd=np.asarray(Image.open(glob.glob(T+'*_head_color.tga')[0]).convert('RGB').resize((500,500))).astype(float)/255;sk=hd[170:215,215:285].reshape(-1,3).mean(0)
    L=A@[.3,.59,.11];mx,mn=A.max(2),A.min(2);sat=(mx-mn)/(mx+1e-3)
    ch=A/(A.sum(2,keepdims=True)+1e-3);cs=sk/sk.sum();skin=(np.abs(ch-cs).sum(2)<.085)&(np.abs(L-(sk@[.3,.59,.11]))<.3)
    if key=='m1':skin&=~((A[...,0]>A[...,1]*2.2));
    if key=='f2':skin=(L>.38)&(A[...,0]>A[...,2]*1.2)
    ex=skin.copy()
    if key=='m2':ex|=(L>.66)&(sat<.16)
    ok=Image.fromarray(((~ex)*255).astype('uint8')).filter(ImageFilter.MedianFilter(7))
    top=np.minimum(np.asarray(mt),np.asarray(ok));bot=np.minimum(np.asarray(mb),np.asarray(ok))
    mt=Image.fromarray(top).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1));mb=Image.fromarray(bot).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1))
    # fold detail, independent of the cloth's own color
    g=np.asarray(Image.fromarray((L*255).astype('uint8')).filter(ImageFilter.GaussianBlur(34))).astype(float)/255
    r=np.clip((L+.06)/(g+.06),.35,1.75);det=(r/1.75*255).astype('uint8')
    Image.merge('RGB',(mt,mb,Image.fromarray(det))).save(f'you/{key}_mask.webp',quality=92,method=6)
    col2=Image.open(glob.glob(T+'*_body_color.tga')[0]).convert('RGB')
    for k in('body','head'):
        Image.open(glob.glob(f'{T}*_{k}_color.tga')[0]).convert('RGB').resize((1024,1024),Image.LANCZOS).save(f'you/{key}_{k}.webp',quality=88,method=6)
        Image.open(glob.glob(f'{T}*_{k}_normal.tga')[0]).convert('RGB').resize((1024,1024),Image.LANCZOS).save(f'you/{key}_{k}_n.webp',quality=90,method=6)
        Image.open(glob.glob(f'{T}*_{k}_specular.tga')[0]).convert('L').resize((512,512),Image.LANCZOS).convert('RGB').save(f'you/{key}_{k}_s.webp',quality=80,method=6)
    if glob.glob(T+'*_opacity_color.tga'):Image.open(glob.glob(T+'*_opacity_color.tga')[0]).convert('RGBA').resize((512,512),Image.LANCZOS).save(f'you/{key}_hair.webp',quality=88,method=6)
    # face landmarks: eye bones and mouth in bind pose
    B=arm.data.bones;P=lambda b:list(arm.matrix_world@B[b].head_local)
    tv=[W[v] for t in tris for v in t.vertices]
    ce=lambda *g:[float(x) for x in np.mean([W[i] for i,d in enumerate(dom) if d in g],0)]
    lips=[W[i] for i,d in enumerate(dom) if d in('Bip01 MUpperLip','Bip01 MBottomLip','Bip01 RUpperlip','Bip01 LUpperlip','Bip01 LMouthBottom','Bip01 RMouthBottom')]
    up=[W[i] for i,d in enumerate(dom) if d in('Bip01 MUpperLip','Bip01 RUpperlip','Bip01 LUpperlip')];lo=[W[i] for i,d in enumerate(dom) if d in('Bip01 MBottomLip','Bip01 LMouthBottom','Bip01 RMouthBottom')]
    print('LIPS',key,np.min(up,0),np.max(up,0),np.min(lo,0),np.max(lo,0))
    my=float((np.min(up,0)[2]+np.max(lo,0)[2])/2);mo=[0.,0.,my]
    META[key]={'eyeR':ce('Bip01 REye'),'eyeL':ce('Bip01 LEye'),'mouth':[mo,mo],'height':float(W[:,2].max())}
    # movement
    anim=pose(arm,a,1);end=int(max(f.range()[1] if hasattr(f,'range') else 0 for f in anim.animation_data.action.layers[0].strips[0].channelbags[0].fcurves));end=min(end,240)
    sc=bpy.context.scene;sc.render.fps=30
    bpy.ops.object.select_all(action='DESELECT');arm.select_set(True);bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='POSE');bpy.ops.pose.select_all(action='SELECT')
    bpy.ops.nla.bake(frame_start=1,frame_end=end,step=4,only_selected=False,visual_keying=True,clear_constraints=True,bake_types={'POSE'});bpy.ops.object.mode_set(mode='OBJECT')
    act=arm.animation_data.action
    for x in list(bpy.data.objects):
        if x not in(arm,o):bpy.data.objects.remove(x,do_unlink=True)
    for x in list(bpy.data.actions):
        if x!=act:bpy.data.actions.remove(x)
    for i,mm in enumerate(m.materials):mm.name=mm.name.split('.')[0].split('_')[-1]
    sc.frame_start=1;sc.frame_end=end
    bpy.ops.export_scene.gltf(filepath=f'you/{key}.glb',export_format='GLB',export_materials='EXPORT',export_image_format='NONE',export_animations=True,export_frame_step=4,export_force_sampling=True,export_optimize_animation_size=True,export_def_bones=False,export_tangents=False,export_yup=True,export_current_frame=False,export_rest_position_armature=True,export_influence_nb=4)
    print('OK',key,end,META[key],flush=True)
json.dump(META,open('you/meta.json','w'))
