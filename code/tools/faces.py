# turns the face points found on the 3D heads (face-points.mjs writes lm.json) into faces.js, with triangles between them
import json,base64,numpy as np
from scipy.spatial import Delaunay
out={}
for q in json.load(open('lm.json')):
    a=np.array(q['xy']).reshape(-1,2);ey=(a[33,1]+a[263,1]+a[133,1]+a[362,1])/4;b=a.copy();b[:,1]-=ey
    b+=np.random.default_rng(1).normal(0,2e-5,b.shape)   # closed lips put points on top of each other: move them apart a little
    t=Delaunay(b).simplices;v=b[t];ar=np.abs((v[:,1,0]-v[:,0,0])*(v[:,2,1]-v[:,0,1])-(v[:,2,0]-v[:,0,0])*(v[:,1,1]-v[:,0,1]))/2;t=t[ar>4e-9]
    out[q['id']]=[round(float(ey),5),base64.b64encode(np.round(b*1e5).astype(np.int16).tobytes()).decode(),base64.b64encode(t.astype(np.uint16).tobytes()).decode()]
open('app/faces.js','w').write('// where 468 points of a face are on each player head, and the triangles between them\nconst FACES='+json.dumps(out,separators=(',',':'))+';\n')
