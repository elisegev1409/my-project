# every recorded movement of the library, once as plain numbers (names, turns, place) so we can look at it and choose
import sys,os,time
sys.argv=[sys.argv[0]]+sys.argv[1:]
sys.path.insert(0,'/home/claude/work/v9/tools')
from moves6 import *
OUT8='/home/claude/work/v9/mv/'
if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2])
    fs=sorted(os.listdir(f'{R}Animations/all_animations_max_motextr_static'))
    pri=lambda f:(0 if 'danc' in f else 1 if 'idle' in f and 'sit' not in f else 2 if 'sit' in f else 3,f)
    fs=sorted(fs,key=pri)
    for f in fs[k::n]:
        nm=f.replace('.max.fbx','')
        if os.path.exists(OUT8+nm+'.npz'):continue
        t=time.time()
        try:
            N,hip,Q,P,d=clip(nm,st=2);np.savez_compressed(OUT8+nm+'.npz',n=N,hip=hip,q=Q.astype(np.float32),p=P.astype(np.float32),d=d);print('OK8',nm,len(Q),round(d,1),round(time.time()-t,1),flush=True)
        except Exception as e:print('BAD8',nm,e,flush=True)
