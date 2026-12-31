# the free body (MakeHuman, CC0): shape of a man and a woman, bones and how the skin follows them
import numpy as np,json,os
D='/home/claude/src9/mhd/'
def obj():
    f=D+'base.npz'
    if os.path.exists(f):
        z=np.load(f,allow_pickle=True);return z['v'],z['vt'],z['f'],z['ft'],z['g'].item()
    v=[];vt=[];F=[];FT=[];G={};g=None
    for l in open(D+'base.obj'):
        p=l.split()
        if not p:continue
        if p[0]=='v':v.append([float(x) for x in p[1:4]])
        elif p[0]=='vt':vt.append([float(x) for x in p[1:3]])
        elif p[0]=='g':g=p[1]
        elif p[0]=='f':
            a=[x.split('/') for x in p[1:]];i=[int(x[0])-1 for x in a];t=[int(x[1])-1 if len(x)>1 and x[1] else 0 for x in a]
            if len(i)==3:i.append(i[2]);t.append(t[2])
            G.setdefault(g,[]).append(len(F));F.append(i);FT.append(t)
    v=np.array(v);vt=np.array(vt);F=np.array(F);FT=np.array(FT);np.savez(f,v=v,vt=vt,f=F,ft=FT,g=np.array(G,dtype=object));return v,vt,F,FT,G
def tgt(n):
    o=np.zeros((19158,3))
    for l in open(D+n+'.target'):
        if l[0]=='#' or not l.strip():continue
        a=l.split();o[int(a[0])]+=[float(x) for x in a[1:4]]
    return o
def body(g,race=(.34,.33,.33),muscle=0,weight=0):
    v,vt,F,FT,G=obj();v=v.copy()
    for w,r in zip(race,('african','asian','caucasian')):v+=w*tgt(f'{r}-{g}-young')
    if muscle>0:v+=muscle*tgt(f'universal-{g}-young-maxmuscle-averageweight')
    if weight>0:v+=weight*tgt(f'universal-{g}-young-averagemuscle-maxweight')
    if weight<0:v+=-weight*tgt(f'universal-{g}-young-averagemuscle-minweight')
    return v*.1,vt,F,FT,G # decimeters -> meters
def bones(v):
    s=json.load(open(D+'default.mhskel'));J={k:v[np.array(i)].mean(0) for k,i in s['joints'].items()}
    return {b:(J[q['head']],J[q['tail']],q['parent']) for b,q in s['bones'].items()}
def weights(n=19158):
    w=json.load(open(D+'default_weights.mhw'))['weights'];names=list(w);W=np.zeros((n,len(names)),np.float32)
    for j,b in enumerate(names):
        for i,x in w[b]:W[int(i),j]=x
    return names,W
