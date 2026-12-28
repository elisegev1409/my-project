# render: python3 shot.py full|prev set(cast|theme) ids
from rb import *
import numpy as np, cv2, limb, look, os, sys, time
C=[('Female_Adult_17','f_idle_touch_hair_01',70,8),('Male_Adult_12','m_idle_neutral_03',150,-14),('Female_Adult_12','f_idle_neutral_06',420,16),('Male_Adult_17','m_idle_waiting_01',565,14),('Female_Adult_05','f_idle_waiting_01',575,-16),('Male_Adult_18','m_idle_breathe_01',60,-18),('Female_Adult_11','f_idle_neutral_09',100,14),('Male_Adult_20','m_idle_neutral_08',1190,18),('Female_Adult_08','f_idle_angry_01',290,-12),('Male_Adult_01','m_idle_neutral_01',220,-16),('Female_Adult_01','f_idle_neutral_06',290,16),('Male_Adult_09','m_idle_look_around_01',10,14),('Male_Adult_06','m_idle_waiting_01',565,-14)]
PAL=[['#ff2e88','#7b4dff','#c8ff2e'],['#00d9ff','#ff7a00','#ffe14d'],['#39ff88','#b04dff','#ffffff'],['#ff3b3b','#2e7bff','#ffffff'],['#ffb300','#ff2bd6','#ff7ab8'],['#c8ff2e','#3b6bff','#ffffff'],['#ff7a00','#8a4dff','#ffd21f'],['#b04dff','#00e5ff','#ff2bd6'],['#2effd5','#ff4d2e','#fff04d'],['#ffd21f','#ff2e88','#2e7bff'],['#4d7bff','#ffb300','#ff2bd6'],['#ff2e2e','#8fb4ff','#ffffff'],['#00e5ff','#ff2e88','#ffffff']]
TP={4:['#ff2bd6','#00e5ff','#ffffff'],7:['#00e5ff','#7b4dff','#ffffff'],2:['#c8ff2e','#00e5ff','#ffffff'],1:['#2e7bff','#ff2e88','#ffffff'],10:['#ff7ab8','#ffb300','#ffffff'],3:['#ff7a00','#ffd21f','#ffffff']}
def img(name,a,nc):
    h,w=a.shape[:2];q=np.ones((h,w,4),np.float32);q[...,:3]=a;i=bpy.data.images.new(name,w,h,alpha=False,float_buffer=True,is_data=nc);i.pixels.foreach_set(q[::-1].ravel());i.update();i.pack() if False else None;return i
def dressup(o,name,L):
    d=limb.data(name);col,mat,e=look.shade(d,L);m=[x for x in o.data.materials if 'body' in x.name][0];n=m.node_tree;N=n.nodes.new;K=n.links.new;b=[x for x in n.nodes if x.type=='BSDF_PRINCIPLED'][0]
    ti=lambda nm,a,nc:(lambda t:(setattr(t,'image',img(nm,a,nc)),t)[1])(N('ShaderNodeTexImage'));tc,tm,te=ti('col',col,True),ti('mat',mat,True),ti('emi',e,True)
    sp=N('ShaderNodeSeparateColor');K(tm.outputs[0],sp.inputs[0]);nm=[x for x in n.nodes if x.type=='NORMAL_MAP'][0]
    lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;K(nm.outputs[0],lw.inputs['Normal']);geo=N('ShaderNodeNewGeometry');sx=N('ShaderNodeSeparateXYZ');K(geo.outputs['Position'],sx.inputs[0]);ma=N('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=1.35;K(lw.outputs['Facing'],ma.inputs[0]);mz=N('ShaderNodeMath');mz.operation='MULTIPLY';mz.inputs[1].default_value=.55;K(sx.outputs[2],mz.inputs[0]);K(mz.outputs[0],ma.inputs[2]);fr=N('ShaderNodeMath');fr.operation='FRACT';K(ma.outputs[0],fr.inputs[0])
    cr=N('ShaderNodeValToRGB');E=cr.color_ramp.elements;cs=[(0,'#ff5cc8'),(.2,'#9a6bff'),(.4,'#46d8ff'),(.6,'#8dffb0'),(.8,'#ffc061'),(1,'#ff5cc8')];E[0].position=0;E[1].position=1
    for p,c in cs[1:-1]:E.new(p)
    for q,(p,c) in zip(E,cs):q.color=(*hexc(c),1)
    K(fr.outputs[0],cr.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';fm=N('ShaderNodeMath');fm.operation='MULTIPLY';fm.inputs[1].default_value=.85;K(sp.outputs[2],fm.inputs[0]);K(fm.outputs[0],mx.inputs[0]);K(tc.outputs[0],mx.inputs[6]);K(cr.outputs[0],mx.inputs[7])
    K(mx.outputs[2],b.inputs['Base Color']);K(sp.outputs[0],b.inputs['Metallic']);K(sp.outputs[1],b.inputs['Roughness']);K(te.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=9.;b.inputs['Sheen Weight'].default_value=.05;nm.inputs[0].default_value=1.
def visor(arm,o,col):
    B=arm.data.bones;W=lambda b:arm.matrix_world@B[b].head_local;names=[g.name for g in o.vertex_groups]
    ce=lambda k:sum(((o.matrix_world@v.co) for v in o.data.vertices if v.groups and names[max(v.groups,key=lambda g:g.weight).group]==k),Vector())/max(1,sum(1 for v in o.data.vertices if v.groups and names[max(v.groups,key=lambda g:g.weight).group]==k))
    e=(ce('Bip01 REye')+ce('Bip01 LEye'))/2;V,Fc=[],[];nx,nz=33,7
    for j in range(nz):
        for i in range(nx):
            t=(i/(nx-1)-.5)*2;an=t*1.32;v=j/(nz-1)*2-1;hh=.0215*(1-.55*abs(t)**2.6);nose=max(0,1-abs(t)/.16)*.007*(v<0);V.append((e.x+math.sin(an)*.0735,e.y+.066-math.cos(an)*.0985-.004*(1-v*v),e.z+.004+v*hh+nose*(-v)))
    for j in range(nz-1):
        for i in range(nx-1):a=j*nx+i;Fc.append((a,a+1,a+nx+1,a+nx))
    me=bpy.data.meshes.new('visor');me.from_pydata(V,[],Fc);[setattr(p,'use_smooth',True) for p in me.polygons];uv=me.uv_layers.new();
    for l in me.loops:uv.data[l.index].uv=((l.vertex_index%nx)/(nx-1),(l.vertex_index//nx)/(nz-1))
    ob=bpy.data.objects.new('visor',me);bpy.context.collection.objects.link(ob);so=ob.modifiers.new('s','SOLIDIFY');so.thickness=.003;g=ob.vertex_groups.new(name='Bip01 Head');g.add(range(len(V)),1,'REPLACE');am=ob.modifiers.new('a','ARMATURE');am.object=arm
    m=bpy.data.materials.new('visor');m.use_nodes=True;n=m.node_tree;b=[x for x in n.nodes if x.type=='BSDF_PRINCIPLED'][0];b.inputs['Base Color'].default_value=(.012,.012,.02,1);b.inputs['Roughness'].default_value=.06;b.inputs['Metallic'].default_value=.4;b.inputs['Coat Weight'].default_value=1
    u=n.nodes.new('ShaderNodeUVMap');s=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(u.outputs[0],s.inputs[0]);p=n.nodes.new('ShaderNodeMath');p.operation='SUBTRACT';p.inputs[1].default_value=.5;n.links.new(s.outputs[1],p.inputs[0]);q=n.nodes.new('ShaderNodeMath');q.operation='ABSOLUTE';n.links.new(p.outputs[0],q.inputs[0]);r=n.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.13;r.inputs[2].default_value=.05;r.inputs[3].default_value=0;r.inputs[4].default_value=13;n.links.new(q.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(*hexc(col),1);me.materials.append(m);return ob
def world(p):
    H_,W_=128,256;a=np.zeros((H_,W_,3),np.float32)+.012;c=[np.array(hexc(x)) for x in p];yy=np.arange(H_)[:,None]/H_;xx=np.arange(W_)[None]/W_
    def strip(u,w,col,k,y0=.12,y1=.86,sl=0.):
        d=np.abs(((xx-u-sl*(yy-.5)+.5)%1)-.5);a[...]+=(np.clip((w-d)/.004,0,1)*(yy>y0)*(yy<y1))[...,None]*col*k
    for u,w,i,k,sl in((.06,.010,0,7,.1),(.16,.022,0,3,.05),(.33,.008,1,8,-.1),(.42,.016,2,3,.08),(.58,.016,2,3,-.08),(.67,.008,0,8,.1),(.84,.022,1,3,-.05),(.94,.010,1,7,-.1)):strip(u,w,c[i],k,sl=sl)
    strip(.30,.035,np.array([1,.96,.9]),2.6,.18,.55);strip(.71,.02,np.array([.8,.9,1]),1.6,.2,.6);a+=np.clip(1-np.abs(yy-.06)/.05,0,1)[...,None]*1.2;a+=np.clip((yy-.62)/.3,0,1)[...,None]*c[0]*.05
    i=img('w',a,True);w=bpy.context.scene.world;n=w.node_tree;t=n.nodes.new('ShaderNodeTexEnvironment');t.image=i;bg=n.nodes['Background'];n.links.new(t.outputs[0],bg.inputs[0]);lp=n.nodes.new('ShaderNodeLightPath');mr=n.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.28;mr.inputs[4].default_value=.95;n.links.new(lp.outputs['Is Glossy Ray'],mr.inputs[0]);n.links.new(mr.outputs[0],bg.inputs[1])
def finish(exr,png,W,H):
    i=bpy.data.images.load(exr);a=np.empty(W*H*4,np.float32);i.pixels.foreach_get(a);a=a.reshape(H,W,4)[::-1];rgb,al=a[...,:3].copy(),a[...,3];rgb=np.nan_to_num(np.clip(rgb,0,60));mx=rgb.max(2,keepdims=True);br=rgb*np.clip((mx-1.35)/(mx+1e-4),0,1);br=np.minimum(br,9);k=W/760;h,w=H//4,W//4;s=cv2.resize(br,(w,h),interpolation=cv2.INTER_AREA);g=0
    for sg,q in((1.6,.16),(5,.20),(16,.18),(38,.12)):g=g+cv2.GaussianBlur(s,(0,0),sg*k)*q
    g=cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC);g=np.clip(g,0,None);ed=np.ones((H,W),np.float32);m=int(70*k);rx=np.clip(np.minimum(np.arange(W),np.arange(W)[::-1])/m,0,1);ry=np.clip(np.minimum(np.arange(H),np.arange(H)[::-1])/m,0,1);ed=(rx[None]*ry[:,None])[...,None];g*=ed*ed*(3-2*ed);out=rgb+g;ga=np.clip(1-np.exp(-g.max(2)*2.2),0,1);na=np.clip(np.maximum(al,1-(1-al)*(1-ga)),0,1);st=out/np.maximum(na,1e-3)[...,None]
    j=bpy.data.images.new('o',W,H,alpha=True,float_buffer=True);q=np.dstack([out,na]).astype(np.float32);j.pixels.foreach_set(q[::-1].ravel());j.update();sc=bpy.context.scene;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.image_settings.color_depth='8';j.save_render(png,scene=sc)
if __name__=='__main__':
    full=sys.argv[1]=='full';st=sys.argv[2];spp,W,H=(44,760,1400) if full else (14,266,490);ids=[int(x) for x in sys.argv[3].split(',')];D='look_full' if full else 'look_prev';os.makedirs(D,exist_ok=True)
    for i in ids:
        t=time.time();n,a,f,y=C[i];L=look.CAST[i] if st=='cast' else look.THEME[i];p=PAL[i] if st=='cast' else TP[i];arm,me=load(n);o=me[0];setup(spp);world(p);dressup(o,n,L)
        if L.get('visor'):visor(arm,o,L['visor'])
        A=pose(arm,a,f);e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
        for q in(arm,A):q.parent=e
        e.rotation_euler[2]=math.radians(y);lights(p,.95);[setattr(q.data,'energy',q.data.energy*.62) for q in bpy.data.objects if q.type=='LIGHT' and q.data.energy in(120,70)];cam(W,H,loc=(0,-4.6,.95),to=(0,0,.915),lens=82);bpy.context.view_layer.update();s=bpy.context.scene;s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='16';fn=f'{D}/{st}{i}';go(os.path.abspath(fn+'.exr'));finish(os.path.abspath(fn+'.exr'),os.path.abspath(fn+'.png'),W,H);print('DONE',st,i,round(time.time()-t),flush=True)
