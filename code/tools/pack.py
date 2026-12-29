# version 5 of the people: smoother bodies (every triangle becomes four, curved), baked soft shadows in the folds,
# skin and cloth shine from the original scans, separate hair, eyes that can look around
from rb import *
import numpy as np, json, zlib, base64, os, sys, cv2
from mathutils import Matrix,Quaternion
from PIL import Image
OUT='/home/claude/work/v5/app/people';os.makedirs(OUT,exist_ok=True)
C=Matrix(((1,0,0),(0,0,1),(0,-1,0)))
ID=['Female_Adult_17','Male_Adult_12','Female_Adult_12','Male_Adult_17','Female_Adult_05','Male_Adult_18','Female_Adult_11','Male_Adult_20','Female_Adult_08','Male_Adult_01','Female_Adult_01','Male_Adult_09','Male_Adult_06',
 'Female_Party_01','Male_Adult_04','Female_Party_02','Male_Adult_16','Female_Adult_15','Male_Adult_10','Female_Adult_06','Male_Adult_15']
def blob(head,arrs):
    h=json.dumps(head,separators=(',',':')).encode();h+=b' '*(-len(h)%4);b=np.uint32(len(h)).tobytes()+h
    for a in arrs:
        x=a.tobytes();b+=x+b'\0'*(-len(x)%4)
    c=zlib.compressobj(9,zlib.DEFLATED,-15);z=c.compress(b)+c.flush();return base64.b64encode(z).decode()
rq=lambda m:(C@m.to_3x3().normalized()).to_quaternion()
def ao(o,mats,size=1024,spp=28):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=False;w=bpy.data.worlds.new('w');s.world=w;s.render.bake.margin=8
    w.light_settings.distance=.22
    ims={}
    for m in o.data.materials:
        k=m.name.split('.')[0].split('_')[-1];im=bpy.data.images.new('ao_'+k,size,size,float_buffer=True);im.colorspace_settings.name='Non-Color';n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im
        for q in m.node_tree.nodes:q.select=False
        n.select=True;m.node_tree.nodes.active=n;ims[k]=im
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    bpy.ops.object.bake(type='AO',use_clear=True)
    r={}
    for k,im in ims.items():
        a=np.array(im.pixels[:],np.float32).reshape(size,size,4)[::-1,:,0];r[k]=cv2.bilateralFilter(a,5,.12,2.2)
    return r
def tess(P,N,UV,J,W,R,V,I,SN):
    # curved split: P positions, V original corner, SN smooth normal per original corner (so both sides of a seam move the same way)
    n=len(P);P,N,UV,R=map(lambda a:[np.array(x,float) for x in a],(P,N,UV,R));J=[dict((j,w) for j,w in zip(a,b) if w) for a,b in zip(J,W)];mid={};O={}
    for k,tri in I.items():
        q=[]
        for a,b,c in tri:
            m=[]
            for x,y in((a,b),(b,c),(c,a)):
                e=(min(x,y),max(x,y))
                if e not in mid:
                    x,y=e;p=(P[x]+P[y])/2;na,nb=SN[V[x]],SN[V[y]];pa=p-np.dot(p-P[x],na)*na;pb=p-np.dot(p-P[y],nb)*nb;mid[e]=len(P);P.append(p*.28+.36*(pa+pb));v=N[x]+N[y];N.append(v/(np.linalg.norm(v)+1e-9));UV.append((UV[x]+UV[y])/2);R.append((R[x]+R[y])/2)
                    w={}
                    for j,t in list(J[x].items())+list(J[y].items()):w[j]=w.get(j,0)+t/2
                    J.append(w)
                m.append(mid[e])
            q+=[(a,m[0],m[2]),(m[0],b,m[1]),(m[2],m[1],c),(m[0],m[1],m[2])]
        O[k]=q
    JJ,WW=[],[]
    for w in J:
        g=sorted(((t,j) for j,t in w.items()),reverse=True)[:4];s=sum(t for t,_ in g);v=[int(round(t/s*255)) for t,_ in g]+[0]*(4-len(g));v[0]+=255-sum(v);JJ.append([j for _,j in g]+[0]*(4-len(g)));WW.append(v)
    return np.array(P),np.array(N),np.array(UV),np.array(JJ),np.array(WW),np.array(R),O
def body(i,tex=1):
    n=ID[i];arm,me=load(n);o=me[0];m=o.data;MW=o.matrix_world;AW=arm.matrix_world;B=arm.data.bones
    names=[b.name for b in sorted(B,key=lambda b:len(b.parent_recursive)) if b.name!='Bip01 Footsteps'];ix={x:j for j,x in enumerate(names)}
    wp={x:C@(AW@B[x].head_local) for x in names};wq={x:rq(AW.to_3x3()@B[x].matrix_local.to_3x3()) for x in names};wp['Bip01']=Vector((0,0,0));wq['Bip01']=Quaternion();bones=[]
    for x in names:
        p=B[x].parent;pp,pq=(wp[p.name],wq[p.name]) if p else (Vector((0,0,0)),Quaternion());lq=pq.inverted()@wq[x];lp=pq.inverted()@(wp[x]-pp);bones.append([ix[p.name] if p else -1]+[round(v,5) for v in(*lp,lq.x,lq.y,lq.z,lq.w)])
    m.calc_loop_triangles();uv=m.uv_layers[0].data;gn=[g.name for g in o.vertex_groups];N3=MW.to_3x3().inverted().transposed();vw=[];reg=[]
    for v in m.vertices:
        g=sorted(((g.weight,ix[gn[g.group]]) for g in v.groups if gn[g.group] in ix and g.weight>0),reverse=True)[:4];t=sum(w for w,_ in g) or 1;w=[int(round(a/t*255)) for a,_ in g]+[0]*(4-len(g));w[0]+=255-sum(w);vw.append(([b for _,b in g]+[0]*(4-len(g)),w))
        d=names[g[0][1]] if g else '';reg.append(1. if d in('Bip01 LEye','Bip01 REye') else 0.)
    SN=np.array([(C@(N3@v.normal)).normalized()[:] for v in m.vertices]);cn=m.corner_normals
    # corners at the same place share one curved normal, so seams never open
    co=np.array([(C@(MW@v.co))[:] for v in m.vertices]);by={}
    for j,p in enumerate(np.round(co,4)):by.setdefault(tuple(p),[]).append(j)
    for l in by.values():
        if len(l)>1:
            s=SN[l].sum(0);s/=np.linalg.norm(s)+1e-9
            for j in l:SN[j]=s
    mats=[x.name.split('.')[0].split('_')[-1] for x in m.materials];key={};P,No,UV,J,W,Rg,V=[],[],[],[],[],[],[];I={}
    for t in m.loop_triangles:
        tr=[]
        for l,vi in zip(t.loops,t.vertices):
            u=uv[l].uv;nn=(C@(N3@cn[l].vector)).normalized();k=(vi,round(u[0],5),round(u[1],5),round(nn.x,1),round(nn.y,1),round(nn.z,1),t.material_index)
            if k not in key:key[k]=len(P);P.append(co[vi]);No.append(nn[:]);UV.append((u[0],1-u[1]));J.append(vw[vi][0]);W.append(vw[vi][1]);Rg.append([reg[vi]]);V.append(vi)
            tr.append(key[k])
        I.setdefault(mats[t.material_index],[]).append(tr)
    # rows of vertices for the split: V must also exist for new points, so only one level
    P,No,UV,J,W,Rg,I2=tess(P,No,UV,J,W,Rg,V,I,SN)
    gr=[];II=[]
    for k,v in I2.items():gr.append([k,len(II)*3,len(v)*3]);II+=v
    II=np.array(II).reshape(-1);w0=co;dm=[gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in m.vertices];sel=lambda q:w0[[j for j,x in enumerate(dm) if x in q]]
    up=sel(('Bip01 MUpperLip','Bip01 RUpperlip','Bip01 LUpperlip'));lo=sel(('Bip01 MBottomLip','Bip01 LMouthBottom','Bip01 RMouthBottom'));R4=lambda a:[round(float(x),4) for x in a]
    head=dict(n=[x.replace('Bip01 ','') for x in names],b=bones,v=len(P),i=len(II),g=gr,eR=R4(sel(('Bip01 REye',)).mean(0)),eL=R4(sel(('Bip01 LEye',)).mean(0)),mo=round(float((up[:,1].min()+lo[:,1].max())/2),4),h=round(float(P[:,1].max()),3),hip=round(wp['Bip01 Pelvis'].y,4))
    q=lambda a,k,t:np.clip(np.round(np.array(a)*k),np.iinfo(t).min,np.iinfo(t).max).astype(t);nr=np.zeros((len(P),4),np.int8);nr[:,:3]=q(No,127,np.int8);nr[:,3]=q(Rg[:,0],127,np.int8)
    s=blob(head,[q(P,15000,np.int16),nr,q(UV,65535,np.uint16),J.astype(np.uint8),W.astype(np.uint8),II.astype(np.uint16)]);open(f'{OUT}/{i}.js','w').write(f"PACK['{i}']='{s}'")
    print('BODY',i,n,'verts',len(P),'tris',len(II)//3,round(len(s)/1024),'KB',gr,flush=True)
    if not tex:return
    A=ao(o,mats);T=f'{R}Avatars/Adults/{n}/Textures/';op=lambda f,md='RGB':Image.open(glob.glob(T+f)[0]).convert(md);rs=lambda im,s:im.resize((s,s),Image.LANCZOS);sv=lambda im,o_,ql:im.save(f'{OUT}/{i}_{o_}.webp',quality=ql,method=6)
    sv(op('*_body_color.tga'),'b2',76);sv(rs(op('*_body_color.tga'),1024),'b',82);sv(rs(op('*_head_color.tga'),1024),'h',88);sv(op('*_head_color.tga'),'h2',80)
    for k,o_ in(('body','n'),('head','i')):
        nm=np.asarray(rs(op(f'*_{k}_normal.tga'),1024));sp=np.asarray(rs(op(f'*_{k}_specular.tga','L'),1024)) if glob.glob(T+f'*_{k}_specular.tga') else np.full((1024,1024),20,np.uint8);a=np.clip(A[k]*255,0,255).astype(np.uint8);sp=np.clip(np.sqrt(sp/255.)*255,0,255).astype(np.uint8)
        sv(Image.fromarray(np.vstack([np.hstack([nm[...,0],nm[...,1]]),np.hstack([sp,a])])),o_,80)
    if glob.glob(T+'*_opacity_color.tga'):sv(rs(op('*_opacity_color.tga','RGBA'),1024),'o',84)
    print('   done',flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):body(i)
