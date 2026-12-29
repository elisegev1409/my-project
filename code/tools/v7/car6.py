# the concept car (CC BY 4.0, Eric Chadwick, DGG) made light enough for a phone, without the logos, in four body shapes
import bpy,sys,json,struct,base64,zlib,math,numpy as np
from mathutils import Matrix,Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/home/claude/assets/car/w/CarConcept.gltf')
O=[o for o in bpy.data.objects if o.type=='MESH']
# material name -> code: 0 paint, 1 second paint, 2 glass, 3 black plastic, 4 tyre, 5 rim, 6 chrome, 7 inside, 8 headlight, 9 brake light, 10 turn light, 11 plate, 12 inside bright, 13 disc
def code(n,o):
    n=n.lower()
    for k,v in(('tire',4),('paint 1',0),('paint 2',1),('glass',2),('tire',4),('rim2',5),('rim1',5),('rim',5),('mirror',6),('headlight',8),('brakelight',9),('signal',10),('license',11),('interior 1',7),('interior 2',7),('interior 3',12),('disc',13),('brake',13),('floormat',7),('dashboard',7),('panel sides',7)):
        if n.startswith(k):return v
    return 3
bb=[Vector((1e9,)*3),Vector((-1e9,)*3)]
for o in O:
    for v in o.data.vertices:
        w=o.matrix_world@v.co
        for i in range(3):bb[0][i]=min(bb[0][i],w[i]);bb[1][i]=max(bb[1][i],w[i])
print('size',[round(bb[1][i]-bb[0][i],2) for i in range(3)],[round(v,2) for v in bb[0]])
import os
LOD=int(os.environ.get('LOD','0'))
skip=(('Interior','Floor','Dash','Seat','Steer','Under','Exhaust') if LOD else ())+('Emblem','Pedal','Engine','HoodUnder','HoodInterior','BrakePad','BrakeDisc','InteriorCage','Axles')
def pts(objs,ratio,mincount=0):
    P=[];N=[];C=[];I=[]
    for o in objs:
        me=o.data
        bpy.context.view_layer.objects.active=o
        for x in bpy.context.selected_objects:x.select_set(False)
        o.select_set(True)
        hi=o.copy();hi.data=me.copy();bpy.context.collection.objects.link(hi)
        # weld what the exporter split, so the reduction does not tear holes
        o.data=me.copy()
        w=o.modifiers.new('w','WELD');w.merge_threshold=.0004
        n=len(me.polygons);r=max(ratio(o,n),min(1,(10 if LOD else 40)/max(1,n)))
        d=o.modifiers.new('d','DECIMATE');d.ratio=r
        t=o.modifiers.new('t','DATA_TRANSFER');t.object=hi;t.use_loop_data=True;t.data_types_loops={'CUSTOM_NORMAL'};t.loop_mapping='POLYINTERP_NEAREST'
        dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();cn=m.corner_normals;mw=o.matrix_world;nm=mw.to_3x3().inverted().transposed();vm={}
        mats=[code(s.material.name if s.material else '',o.name) for s in o.material_slots] or [3]
        for lt in m.loop_triangles:
            c=mats[min(lt.material_index,len(mats)-1)];ix=[]
            for li,vi in zip(lt.loops,lt.vertices):
                nn=(nm@Vector(cn[li].vector)).normalized();k=(vi,*(round(v*(5 if LOD else 24)) for v in nn),c)
                if k not in vm:
                    vm[k]=len(P);p=mw@m.vertices[vi].co;P.append((p.x,p.z,-p.y));N.append((nn.x,nn.z,-nn.y));C.append(c)
                ix.append(vm[k])
            if len(set(ix))==3:I.append(ix)
        e.to_mesh_clear();bpy.data.objects.remove(hi)
    return np.array(P,np.float32),np.array(N,np.float32),np.array(C,np.uint8),np.array(I,np.uint32)
TY=[o for o in O if any(s.material and s.material.name.startswith('Tire') for s in o.material_slots)]
def mid(o):
    b=[o.matrix_world@Vector(q) for q in o.bound_box];return sum(b,Vector())/8
wl=[o for o in O if o.name.startswith('WheelRearL')];c0=mid([o for o in wl if 'Rim' in o.name][0]);tl=min(TY,key=lambda o:(mid(o)-c0).length)
body=[o for o in O if not o.name.startswith('Wheel') and o not in TY and not any(s in o.name for s in skip) and 'Wipers' not in o.name];wheel=[o for o in wl if 'BrakePad' not in o.name]+[tl]
print(len(body),[o.name for o in wheel])
T=float(sys.argv[1]) if len(sys.argv)>1 else 1
def rb(o,n):
    k=o.name
    if 'Interior' in k:return min(1,.16*T)
    if any(s in k for s in('Paint','Color1','Color2','RoofPanel','Hood','Panels')):return min(1,.30*T)
    if any(s in k for s in('Underside','Grill','grill')):return min(1,.10*T)
    if 'Window' in k or 'Wind' in k:return min(1,.35*T)
    return min(1,.25*T)
def rw(o,n):return min(1,(.16 if 'Rim' in o.name else 1 if o in TY else .55)*T)
P,N,C,I=pts(body,rb);print('body',len(P),len(I));PW,NW,CW,IW=pts(wheel,rw);print('wheel',len(PW),len(IW))
# wheel centers
cen={}
for q in('FrontL','FrontR','RearL','RearR'):
    b=[1e9]*3+[-1e9]*3
    for o in O:
        if o.name.startswith('Wheel'+q) and 'Rim' in o.name:
            for v in o.data.vertices:
                w=o.matrix_world@v.co;p=(w.x,w.z,-w.y)
                for i in range(3):b[i]=min(b[i],p[i]);b[i+3]=max(b[i+3],p[i])
    cen[q]=[(b[i]+b[i+3])/2 for i in range(3)]+[(b[4]-b[1])/2]
print(cen,{int(c):int((C==c).sum()) for c in set(C)})
PW=PW-np.array(cen['RearL'][:3],np.float32);print('wheel box',PW.min(0),PW.max(0))
def enc(P,N,C,I):
    lo,hi=P.min(0),P.max(0);q=np.round((P-lo)/(hi-lo)*65535).astype('<u2');n=np.round(N*127).astype(np.int8);assert len(P)<65536
    raw=q.tobytes()+n.tobytes()+C.tobytes();pad=(4-len(raw)%4)%4;raw+=b'\0'*pad+I.astype('<u2').tobytes()
    return {'n':len(P),'i':int(I.size),'lo':[round(float(v),4) for v in lo],'hi':[round(float(v),4) for v in hi],'d':raw}
out={}
B=[enc(P,N,C,I),enc(PW,NW,CW,IW)];blob=b''
for b in B:b['o']=len(blob);blob+=b.pop('d');blob+=b'\0'*((4-len(blob)%4)%4)
z=zlib.compressobj(9,zlib.DEFLATED,-15);d=z.compress(blob)+z.flush();meta={'b':B[0],'w':B[1],'c':cen}
name=sys.argv[2] if len(sys.argv)>2 else 'car'
open('/home/claude/work/v6/app/'+name+'.js','w').write('// Car Concept by Eric Chadwick, Darmstadt Graphics Group, CC BY 4.0. made lighter, logos taken off\nwindow.CARPK='+json.dumps({'m':meta,'d':base64.b64encode(d).decode()},separators=(',',':'))+';\n')
print('file',len(d)*4//3)
