# the same car with few triangles, for streets full of cars: parts are joined by material and reduced together
import re,sys,runpy,os
src=open('car6.py').read();a=src.index('P,N,C,I=pts(body,rb)');b=src.index('# wheel centers');exec(src[:a].replace("'Dash','Seat','Steer','Under','Exhaust'","'Dash','Seat','Steer','Exhaust'"))
SMALL=.30
KIND={'p':(0,),'q':(1,),'g':(2,),'k':(3,6,5,13),'h':(8,),'b':(9,),'t':(10,),'T':(4,)}
def group(objs,codes,target,flat=20):
    import bmesh
    bm=bmesh.new()
    for o in objs:
        mats=[code(s.material.name if s.material else '',o.name) for s in o.material_slots] or [3];me=o.data
        t=bmesh.new();t.from_mesh(me);t.transform(o.matrix_world);kill=[f for f in t.faces if mats[min(f.material_index,len(mats)-1)] not in codes];bmesh.ops.delete(t,geom=kill,context='FACES');m=bpy.data.meshes.new('x');t.to_mesh(m);t.free();bm.from_mesh(m)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.004);
    seen=set();kill=[]
    for v in bm.verts:
        if v in seen:continue
        st=[v];isl=[];seen.add(v)
        while st:
            u=st.pop();isl.append(u)
            for e in u.link_edges:
                w=e.other_vert(u)
                if w not in seen:seen.add(w);st.append(w)
        xs=[max(u.co[i] for u in isl)-min(u.co[i] for u in isl) for i in range(3)]
        if sorted(xs)[2]<SMALL or False:kill+=isl
    bmesh.ops.delete(bm,geom=kill,context='VERTS');me=bpy.data.meshes.new('g');bm.to_mesh(me);n=len(me.polygons);bm.free();o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o)
    d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,target/max(1,n));dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();me2=bpy.data.meshes.new_from_object(e);bpy.data.objects.remove(o)
    # smooth, but keep hard edges
    bm=bmesh.new();bm.from_mesh(me2);bmesh.ops.triangulate(bm,faces=bm.faces);bm.normal_update();P=[];N=[];C=[];I=[]
    from mathutils import Vector
    for f in bm.faces:
        ix=[]
        for v in f.verts:
            s=Vector((0,0,0))
            for g in v.link_faces:
                if g.normal.dot(f.normal)>.62:s+=g.normal*g.calc_area()
            s=s.normalized() if s.length>0 else f.normal;ix.append(len(P));P.append((v.co.x,v.co.z,-v.co.y));N.append((s.x,s.z,-s.y));C.append(codes[0])
        I.append(ix)
    bm.free();K={};P2=[];N2=[];C2=[];M=[]
    for p,n2,c in zip(P,N,C):
        k=(*[round(v,3) for v in p],*[round(v*8) for v in n2],c)
        if k not in K:K[k]=len(P2);P2.append(p);N2.append(n2);C2.append(c)
        M.append(K[k])
    return P2,N2,C2,[[M[j] for j in q] for q in I],n
def build(spec,objs):
    P=[];N=[];C=[];I=[]
    for k,t in spec:
        a,b,c,i,n=group(objs,KIND[k] if k in KIND else k,t);o=len(P);P+=a;N+=b;C+=c;I+=[[j+o for j in q] for q in i if len(set(q))==3];print(k,n,'->',len(i))
    return np.array(P,np.float32),np.array(N,np.float32),np.array(C,np.uint8),np.array(I,np.uint32)
body=[o for o in O if not o.name.startswith('Wheel') and o not in TY and not any(s in o.name for s in skip+('Interior','Floor','Dash','Seat','Steer','HoodUnder','Wiper','Handle','WindowGasket','Turnsign','Engine','License','MirrorColor2'))]
F=float(sys.argv[1]);P,N,C,I=build([('p',950*F),('q',190*F),('g',200*F),('k',420*F),('h',90*F),('b',80*F)],body);print('body',len(P),len(I))
wheel=[o for o in O if o.name.startswith('WheelRearL')];KIND['R']=(5,6,3,13);PW,NW,CW,IW=build([('R',150*F**.5)],wheel);print('wheel',len(PW),len(IW))
sys.argv=['x','1',sys.argv[2]];exec(src[b:])
