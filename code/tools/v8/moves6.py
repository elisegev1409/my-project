# the recorded movements, whole and fine: every clip at 15 pictures a second with all fingers. the app fills in between with curves
from rb import *
import numpy as np, json, zlib, base64, sys, os
from mathutils import Matrix,Quaternion
OUT='/home/claude/work/v8/app/people'
C=Matrix(((1,0,0),(0,0,1),(0,-1,0)))
D=lambda f:f'{R}Animations/all_animations_max_motextr_'+('xy' if '_walk_' in f else 'static')+f'/{f}.max.fbx'
def imp(f):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=D(f));A=[x for x in bpy.data.objects if x.type=='ARMATURE'][0]
    a=A.animation_data.action.frame_range if A.animation_data and A.animation_data.action else (1,1);return A,int(a[0]),int(a[1])
def rq(m):
    q=(C@m.to_3x3().normalized()).to_quaternion();return q
def clip(f,a=None,b=None,st=2):
    A,s,e=imp(f);a=a or s;b=b or e
    names=[x.name for x in sorted(A.data.bones,key=lambda b:len(b.parent_recursive)) if x.name not in('Bip01','Bip01 Footsteps') and not any(q.name=='Bip01 Head' for q in x.parent_recursive) and 'Nub' not in x.name]
    par={x:(A.data.bones[x].parent.name if A.data.bones[x].parent else None) for x in names};hip=(A.matrix_world@A.data.bones['Bip01 Pelvis'].head_local).z
    P,Qs,Fc=[],[],[]
    for q in range(a,b+1,st):
        bpy.context.scene.frame_set(q);ev=A.evaluated_get(bpy.context.evaluated_depsgraph_get());w={x:rq(ev.matrix_world.to_3x3()@ev.pose.bones[x].matrix.to_3x3()) for x in names};P.append((C@(ev.matrix_world@ev.pose.bones['Bip01 Pelvis'].head))[:]);row=[];v=C@(ev.matrix_world@ev.pose.bones['Bip01 L Thigh'].head)-C@(ev.matrix_world@ev.pose.bones['Bip01 R Thigh'].head);Fc.append((-v.z,v.x))
        for x in names:
            p=par[x];l=(w[p].inverted() if p in w else Quaternion())@w[x];row.append((l.x,l.y,l.z,l.w))
        Qs.append(row)
    Q=np.array(Qs);P=np.array(P)
    # everybody faces the camera at the start: the whole recording is turned by its average direction
    if '_walk_' not in f:
        m=np.array(Fc);m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-9;m=m.mean(0);yw=-math.atan2(m[0],m[1]);ry=Quaternion((0,1,0),yw);k=names.index('Bip01 Pelvis');print('TURN',f,round(math.degrees(yw)),flush=True)
        for t in range(len(Q)):q=ry@Quaternion((Q[t,k,3],Q[t,k,0],Q[t,k,1],Q[t,k,2]));Q[t,k]=(q.x,q.y,q.z,q.w);P[t]=(ry@Vector(P[t]))[:]
    for t in range(1,len(Q)):
        s_=np.sign((Q[t]*Q[t-1]).sum(-1,keepdims=True));s_[s_==0]=1;Q[t]*=s_
    return [x.replace('Bip01 ','') for x in names],hip,Q,P,(len(Q)-1)*st/30
if __name__=='__main__' and sys.argv[1]=='list':
    for f in sorted(os.listdir(f'{R}Animations/all_animations_max_motextr_static'))+sorted(os.listdir(f'{R}Animations/all_animations_max_motextr_xy')):
        n=f.replace('.max.fbx','')
        if n.startswith(sys.argv[2]):
            A,a,b=imp(n);print('CLIP',n,a,b,round((b-a)/30,1),flush=True)
# name: [file, first picture, last picture, step]. two files per kind of body: what everybody needs at once, and the rest
SET={'m':[dict(idle=('m_idle_neutral_04',),breathe=('m_idle_breathe_02',),walk=('m_walk_cool_02',1,35,1),strut=('m_walk_cool_01',1,39,1),stroll=('m_walk_stroll_01',None,None,1),win=('m_cheer_04',),clap=('m_claphands_01',),crouch=('m_crouch_idle',1,60,6),spread=('m_idle_stretch_arms_01',20,60,2)),
  dict(idle2=('m_idle_neutral_07',),wait=('m_idle_waiting_01',),wait2=('m_idle_waiting_02',1,700),look=('m_idle_look_around_01',),shake=('m_idle_shake_arms_01',),stretch=('m_idle_stretch_arms_01',),talk=('m_gestic_talk_cool',1,760),show=('m_gestic_presentation_left_01',1,420),listen=('m_gestic_listen_accept_01',),cheer=('m_cheer_05',),party=('m_cheer_01',1,330))],
 'f':[dict(idle=('f_idle_neutral_04',),breathe=('f_idle_breathe_02',),walk=('f_walk_self-assured',1,37,1),strut=('f_walk_extremefemale',1,31,1),stroll=('f_walk_stroll_01',None,None,1),win=('f_cheer_05',),clap=('f_claphands_01',1,240),crouch=('f_crouch_idle',1,60,6),spread=('f_idle_stretch_arms_01',110,150,2)),
  dict(idle2=('f_idle_neutral_08',),wait=('f_idle_waiting_01',),wait2=('f_idle_move_leg_01',),look=('f_idle_look_around_01',),hairt=('f_idle_touch_hair_01',),shake=('f_idle_shake_arms_01',),stretch=('f_idle_stretch_arms_01',),talk=('f_gestic_talk_self-assured_01',1,760),show=('f_gestic_presentation_left_01',1,420),listen=('f_gestic_listen_self-assured_01',1,420),cheer=('f_cheer_04',),party=('f_cheer_01',1,330))]}
def pack(g,part):
    H={'c':{},'q':8191};A_=[];off=0
    for k,v in SET[g][part].items():
        f,a,b,st=(list(v)+[None]*4)[:4];st=st or 2;n,hip,Q,P,dur=clip(f,a,b,st);H['n']=n;H['hip']=round(hip,4);sp=0.
        if '_walk_' in f:T_=np.arange(len(P))*st/30;sp=float((P[-1,2]-P[0,2])/dur);P[:,2]-=P[0,2]+sp*T_;P[:,0]-=P[:,0].mean()
        else:P[:,0]-=P[0,0]*.5+P[:,0].mean()*.5;P[:,2]-=P[:,2].mean()
        w=np.where(Q[...,3:]<0,-1.,1.);A_.append((np.round(Q[...,:3]*w*8191).astype(np.int16),np.round(P*1e4).astype(np.int16)));H['c'][k]=[off,len(Q),round(dur,4),round(sp,3)];off+=len(Q);print('MOVE',g,k,len(Q),round(dur,1),round(sp,2),flush=True)
    raw=[]
    for q,p in A_:
        for x in(q.reshape(len(q),-1),p):
            d=np.diff(x.astype(np.int32),axis=0,prepend=0).astype(np.int16).T.astype('<i2').tobytes();b=np.frombuffer(d,np.uint8);raw.append(np.concatenate([b[0::2],b[1::2]]).tobytes())
    h=json.dumps(H,separators=(',',':')).encode();h+=b' '*(-len(h)%4);z=zlib.compressobj(9,zlib.DEFLATED,-15);s=base64.b64encode(z.compress(np.uint32(len(h)).tobytes()+h+b''.join(raw))+z.flush()).decode()
    nm=g+('' if part==0 else '2');open(f'{OUT}/{nm}.js','w').write(f"PACK['{nm}']='{s}'");print('PACKED',nm,off,'pictures',round(len(s)/1024),'KB',flush=True)
if __name__=='__main__' and sys.argv[1]=='pack':
    for q in(0,1):pack(sys.argv[2],q)
