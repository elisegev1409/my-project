import sys;sys.path.insert(0,'/home/claude/work/v8/tools')
from moves6 import *
for nm in [f'{g}_dancing_{k}' for g,l in(('f',('affective','aggressive','cool','neutral','silly')),('m',('aggressive','cool','neutral','silly'))) for k in l]+['f_cheer_01','m_cheer_01','m_wave_02']:
    N,hip,Q,P,d=clip(nm,st=1);np.savez_compressed('/home/claude/work/v8/mv30/'+nm+'.npz',n=N,hip=hip,q=Q.astype(np.float32),p=P.astype(np.float32),d=d);print('OK30',nm,len(Q),round(d,1),flush=True)
