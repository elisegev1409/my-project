# reads the open SAFE detector (Apache-2.0, Ouxiang Li and others, KDD 2025) without torch and runs it with jax
import zipfile,pickle,io,numpy as np,sys
def load(p='/home/claude/assets/safe/SAFE-main/checkpoint/checkpoint-best.pth'):
    z=zipfile.ZipFile(p);root=[n for n in z.namelist() if n.endswith('data.pkl')][0][:-8]
    class St:
        def __init__(s,t,k,n):s.a=np.frombuffer(z.read(root+'data/'+k),t)[:n]
    def rebuild(st,off,size,stride,*a):
        if len(size)==0:return st.a[off]
        n=int(np.prod(size));return np.lib.stride_tricks.as_strided(st.a[off:],size,[s*st.a.itemsize for s in stride]).copy() if n else np.zeros(size)
    T={'FloatStorage':np.float32,'LongStorage':np.int64,'HalfStorage':np.float16,'DoubleStorage':np.float64,'IntStorage':np.int32}
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2':return rebuild
            if n in T:return T[n]
            if n=='OrderedDict':
                from collections import OrderedDict;return OrderedDict
            if n=='_rebuild_parameter':return lambda d,*a:d
            class X:
                def __init__(s,*a,**k):pass
                def __setstate__(s,x):pass
            return X
        def persistent_load(s,pid):return St(pid[1],pid[2],pid[4])
    return U(io.BytesIO(z.read(root+'data.pkl'))).load()
if __name__=='__main__':
    d=load();print(type(d),list(d.keys())[:8]);m=d.get('model',d);k=0
    for n,v in m.items():
        if hasattr(v,'shape'):k+=v.size
    print(len(m),k,[ (n,v.shape) for n,v in list(m.items())[:12]])
