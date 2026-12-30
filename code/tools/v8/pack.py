# packs every person into a small file for the app: body, bones, limb coordinates; and the shared movements
from rb import *
import numpy as np, json, zlib, base64, os, sys, limb, cv2
from mathutils import Matrix,Quaternion
from PIL import Image
OUT='/home/claude/work/p';os.makedirs(OUT,exist_ok=True)
C=Matrix(((1,0,0),(0,0,1),(0,-1,0)))   # blender to screen axes
ID=['Female_Adult_17','Male_Adult_12','Female_Adult_12','Male_Adult_17','Female_Adult_05','Male_Adult_18','Female_Adult_11','Male_Adult_20','Female_Adult_08','Male_Adult_01','Female_Adult_01','Male_Adult_09','Male_Adult_06']
def blob(head,arrs):
    h=json.dumps(head,separators=(',',':')).encode();h+=b' '*(-len(h)%4);b=np.uint32(len(h)).tobytes()+h
    for a in arrs:
        x=a.tobytes();b+=x+b'\0'*(-len(x)%4)
    c=zlib.compressobj(9,zlib.DEFLATED,-15);z=c.compress(b)+c.flush();return base64.b64encode(z).decode()
def rq(m):
    q=(C@m.to_3x3().normalized()).to_quaternion();return q
def body(i):
    n=ID[i];d=limb.data(n);arm,me=load(n);o=me[0];m=o.data;MW=o.matrix_world;AW=arm.matrix_world;B=arm.data.bones
    names=[];[names.append(b.name) for b in sorted(B,key=lambda b:len(b.parent_recursive)) if b.name!='Bip01 Footsteps'];ix={x:j for j,x in enumerate(names)}
    wp={x:C@(AW@B[x].head_local) for x in names};wq={x:rq(AW.to_3x3()@B[x].matrix_local.to_3x3()) for x in names};wp['Bip01']=Vector((0,0,0));wq['Bip01']=Quaternion()
    bones=[]
    for x in names:
        p=B[x].parent;pp,pq=(wp[p.name],wq[p.name]) if p else (Vector((0,0,0)),Quaternion());lq=pq.inverted()@wq[x];lp=pq.inverted()@(wp[x]-pp);bones.append([ix[p.name] if p else -1]+[round(v,5) for v in(*lp,lq.x,lq.y,lq.z,lq.w)])
    m.calc_loop_triangles();uv=m.uv_layers[0].data;gn=[g.name for g in o.vertex_groups];key={};P,No,UV,Jn,Wt,Lb=[],[],[],[],[],[];idx={};N3=MW.to_3x3().inverted().transposed();vw=[]
    for v in m.vertices:
        g=sorted(((g.weight,ix[gn[g.group]]) for g in v.groups if gn[g.group] in ix and g.weight>0),reverse=True)[:4];t=sum(w for w,_ in g) or 1;w=[int(round(a/t*255)) for a,_ in g]+[0]*(4-len(g));w[0]+=255-sum(w);vw.append(([b for _,b in g]+[0]*(4-len(g)),w))
    cn=m.corner_normals;rmap={0:0,1:1,2:-1,3:-2,4:3}
    mats=[x.name.split('.')[0].split('_')[-1] for x in m.materials]
    for t in m.loop_triangles:
        for l,vi in zip(t.loops,t.vertices):
            u=uv[l].uv;nn=(C@(N3@cn[l].vector)).normalized();k=(vi,round(u[0],5),round(u[1],5),round(nn.x,1),round(nn.y,1),round(nn.z,1))
            if k not in key:
                key[k]=len(P);p=C@(MW@m.vertices[vi].co);P.append(p[:]);No.append(nn[:]);UV.append((u[0],1-u[1]));Jn.append(vw[vi][0]);Wt.append(vw[vi][1]);Lb.append((d['s'][vi]/2,d['ca'][vi]/2,d['sa'][vi]/2,rmap[int(d['reg'][vi])]/4))
            idx.setdefault(mats[t.material_index],[]).append(key[k])
    gr=[];I=[]
    for k,v in idx.items():gr.append([k,len(I),len(v)]);I+=v
    W=np.array(P);dm=[gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in m.vertices];w0=np.array([(C@(MW@v.co))[:] for v in m.vertices]);ce=lambda q:w0[[j for j,x in enumerate(dm) if x==q]].mean(0)
    up=w0[[j for j,x in enumerate(dm) if x in('Bip01 MUpperLip','Bip01 RUpperlip','Bip01 LUpperlip')]];lo=w0[[j for j,x in enumerate(dm) if x in('Bip01 MBottomLip','Bip01 LMouthBottom','Bip01 RMouthBottom')]]
    R4=lambda a:[round(float(x),4) for x in a]
    head=dict(n=[x.replace('Bip01 ','') for x in names],b=bones,v=len(P),i=len(I),g=gr,eR=R4(ce('Bip01 REye')),eL=R4(ce('Bip01 LEye')),mo=round(float((up[:,1].min()+lo[:,1].max())/2),4),h=round(float(W[:,1].max()),3),hip=round(wp['Bip01 Pelvis'].y,4))
    q=lambda a,k,t:np.clip(np.round(np.array(a)*k),np.iinfo(t).min,np.iinfo(t).max).astype(t);nr=np.zeros((len(P),4),np.int8);nr[:,:3]=q(No,127,np.int8)
    s=blob(head,[q(P,15000,np.int16),nr,q(UV,65535,np.uint16),np.array(Jn,np.uint8),np.array(Wt,np.uint8),q(Lb,32767,np.int16),np.array(I,np.uint16)]);open(f'{OUT}/{i}.js','w').write(f"PACK['{i}']='{s}'")
    T=f'{R}Avatars/Adults/{n}/Textures/';o_=lambda f,sz,out,ql,md='RGB':Image.open(glob.glob(T+f)[0]).convert(md).resize((sz,sz),Image.LANCZOS).save(f'{OUT}/{i}_{out}.webp',quality=ql,method=6)
    us=i in(0,1,6,12);o_('*_body_color.tga',1024,'b',84);o_('*_body_normal.tga',1024,'n',84);o_('*_head_color.tga',1024,'h',88);o_('*_head_normal.tga',1024 if us else 512,'i',86)
    if glob.glob(T+'*_opacity_color.tga'):o_('*_opacity_color.tga',512,'o',86,'RGBA')
    a=np.dstack([cv2.resize(d[k],(1024,1024),interpolation=cv2.INTER_AREA) for k in('top','bot','det')]);Image.fromarray(a).save(f'{OUT}/{i}_m.webp',quality=88,method=6)
    print('BODY',i,n,len(P),len(I)//3,len(names),round(len(s)/1024),'KB',head['g'],head['hip'],flush=True)
S,X='static','xy'
CL={'m':dict(idle=(S,'m_idle_neutral_03',1,241,4),walk=(X,'m_walk_cool_02',1,35,1),strut=(X,'m_walk_cool_01',1,39,1),pose=(S,'m_idle_waiting_01',520,640,4),win=(S,'m_cheer_04',12,190,2),clap=(S,'m_claphands_01',30,150,2),crouch=(S,'m_crouch_idle',1,60,6),spread=(S,'m_idle_stretch_arms_01',20,60,4)),
 'f':dict(idle=(S,'f_idle_neutral_03',1,241,4),walk=(X,'f_walk_self-assured',1,37,1),strut=(X,'f_walk_extremefemale',1,31,1),pose=(S,'f_idle_waiting_01',540,660,4),win=(S,'f_cheer_05',14,180,2),clap=(S,'f_claphands_01',60,180,2),crouch=(S,'f_crouch_idle',1,60,6),spread=(S,'f_idle_stretch_arms_01',110,150,4))}
def moves(g):
    head={'c':{}};A_=[];off=0;names=None
    for k,(d,f,a,b,st) in CL[g].items():
        bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=f'{R}Animations/all_animations_max_motextr_{d}/{f}.max.fbx');A=[x for x in bpy.data.objects if x.type=='ARMATURE'][0]
        if names is None:names=[x.name for x in sorted(A.data.bones,key=lambda b:len(b.parent_recursive)) if x.name not in('Bip01','Bip01 Footsteps') and not any(q.name=='Bip01 Head' for q in x.parent_recursive) and 'Nub' not in x.name];head['n']=[x.replace('Bip01 ','') for x in names];head['hip']=round((A.matrix_world@A.data.bones['Bip01 Pelvis'].head_local).z,4);par={x:(A.data.bones[x].parent.name if A.data.bones[x].parent else None) for x in names}
        fr=list(range(a,b+1,st));P,Qs=[],[]
        for q in fr:
            bpy.context.scene.frame_set(q);ev=A.evaluated_get(bpy.context.evaluated_depsgraph_get());w={x:rq(ev.matrix_world.to_3x3()@ev.pose.bones[x].matrix.to_3x3()) for x in names};P.append((C@(ev.matrix_world@ev.pose.bones['Bip01 Pelvis'].head))[:]);row=[]
            for x in names:
                p=par[x];lq=(w[p].inverted() if p in w else Quaternion())@w[x];row.append((lq.x,lq.y,lq.z,lq.w))
            Qs.append(row)
        Qs=np.array(Qs)
        for t in range(1,len(Qs)):
            f_=np.sign((Qs[t]*Qs[t-1]).sum(-1,keepdims=True));f_[f_==0]=1;Qs[t]*=f_
        P=np.array(P);dur=(fr[-1]-fr[0])/30;sp=0.
        if d==X:sp=float((P[-1,2]-P[0,2])/dur);P[:,2]-=P[0,2]+sp*np.array([(q-fr[0])/30 for q in fr]);P[:,0]-=P[:,0].mean()
        else:P[:,0]-=P[:,0].mean();P[:,2]-=P[:,2].mean()
        head['c'][k]=[off,len(fr),round(dur,4),round(sp,3)];off+=len(fr);A_.append((Qs,P));print('MOVE',g,k,len(fr),round(dur,2),round(sp,2),P.min(0).round(3),P.max(0).round(3),flush=True)
    Q=np.concatenate([a for a,_ in A_]);P=np.concatenate([b for _,b in A_]);s=blob(head,[np.clip(np.round(Q*32767),-32767,32767).astype(np.int16),np.round(P*10000).astype(np.int16)]);open(f'{OUT}/{g}.js','w').write(f"PACK['{g}']='{s}'");print('MOVES',g,Q.shape,round(len(s)/1024),'KB')
if __name__=='__main__':
    for g in 'mf':moves(g)
    for i in range(13):body(i)
