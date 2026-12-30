# packs the open detector for the phone: batch norm melted into the layers, weights as small whole numbers
import sys,json,struct,base64,zlib,numpy as np;sys.path.insert(0,'/home/claude/work/v6/tools')
from safe_np import load
M=load()['model'];L=[];blob=b''
def conv(n,b):
    global blob
    w=np.asarray(M[n+'.weight'],np.float32);g,be,m,v=[np.asarray(M[b+'.'+k],np.float32) for k in('weight','bias','running_mean','running_var')];s=g/np.sqrt(v+1e-5);w=w*s[:,None,None,None];bi=be-m*s;put(n,w.transpose(2,3,1,0),bi)
def put(n,w,b):# last axis = output
    global blob
    sc=np.abs(w).reshape(-1,w.shape[-1]).max(0)/127+1e-12;q=np.clip(np.round(w/sc),-127,127).astype(np.int8);L.append([n,list(w.shape)]);blob+=q.tobytes()+b'\0'*((4-q.size%4)%4)+sc.astype('<f4').tobytes()+b.astype('<f4').tobytes()
conv('conv1','bn1')
for l,k in(('layer1',3),('layer2',4)):
    for i in range(k):
        for c in(1,2,3):conv(f'{l}.{i}.conv{c}',f'{l}.{i}.bn{c}')
        if i==0:conv(f'{l}.{i}.downsample.0',f'{l}.{i}.downsample.1')
put('fc',np.asarray(M['fc1.weight'],np.float32).T,np.asarray(M['fc1.bias'],np.float32))
h=json.dumps(L,separators=(',',':')).encode();h+=b' '*((4-(len(h)+4)%4)%4);z=zlib.compressobj(9,zlib.DEFLATED,-15);d=z.compress(struct.pack('<I',len(h))+h+blob)+z.flush()
open('/home/claude/work/v6/app/m_real.js','w').write("// SAFE, a detector for AI pictures by Ouxiang Li, Jiayin Cai, Yanbin Hao, Xiaolong Jiang, Yao Hu, Fuli Feng (KDD 2025), Apache License 2.0. changed: weights stored as small whole numbers\n(window.PACK??={}).real='"+base64.b64encode(d).decode()+"'");print(len(L),len(blob),len(d)*4//3)
