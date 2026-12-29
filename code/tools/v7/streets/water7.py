# the real coast, lakes and rivers around every chosen city, out of the open geo-maps files (10 meters)
import json,math,pickle,sys,gc,os
import numpy as np,shapely
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely import affinity
N='/home/claude/osm/npm/';S=json.load(open('/tmp/streets/sel.json'));src=open('/home/claude/work/v7/app/data.js').read();i=src.index('const CITY=')+11;C=json.loads(src[i:src.index('];',i)+1].replace("'",'"').replace(',-.',',-0.').replace(',.',',0.').replace('[.','[0.'))
OLD=pickle.load(open('/tmp/streets/water7.pkl','rb')) if os.path.exists('/tmp/streets/water7.pkl') else {}
K=[q for q in [(f'm{k}',c[7],c[8],3150) for k,c in enumerate(C)]+[(f"x{k}",s['la'],s['lo'],2150) for k,s in enumerate(S)] if q[0] not in OLD]
B=[(lo-W/111320/math.cos(math.radians(la)),la-W/110574,lo+W/111320/math.cos(math.radians(la)),la+W/110574) for _,la,lo,W in K];T=shapely.STRtree([box(*b) for b in B]);out={k[0]:{} for k in K}
for kind in('lands','lakes','rivers'):
    d=json.load(open(N+kind+'/package/map.geo.json'));gs=d['geometries'] if d['type']=='GeometryCollection' else [q['geometry'] for q in d.get('features',[])] or [d];n=0
    while gs:
        g=gs.pop();cs=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
        for rings in cs:
            r=np.array(rings[0],float)[:,:2]
            if len(r)<4:continue
            a,b=r.min(0);c,e=r.max(0);j=T.query(box(a,b,c,e))
            if not len(j):continue
            p=Polygon(r,[h for h in rings[1:] if len(h)>3]);n+=1
            for k in j:
                try:
                    q=shapely.clip_by_rect(p,*B[k])
                    if not q.is_empty:out[K[k][0]].setdefault(kind,[]).append(q.buffer(0))
                except Exception as x:print(K[k][0],kind,str(x)[:80])
        del g
    del d,gs;gc.collect();print(kind,n,flush=True)
R=OLD
for (key,la,lo,W),b in zip(K,B):
    kx=111320*math.cos(math.radians(la));ky=110574;tf=lambda g:affinity.affine_transform(g,[kx,0,0,ky,-lo*kx,-la*ky]);w=box(-W,-W,W,W);o=out[key]
    land=unary_union([tf(g) for g in o['lands']]).buffer(0) if o.get('lands') else None;wat=[w.difference(land)] if land is not None else []
    wat+=[tf(g).buffer(0) for k in('lakes','rivers') for g in o.get(k,[])];R[key]=(unary_union(wat).intersection(w).buffer(0) if wat else Polygon(),bool(o.get('lands')))
pickle.dump(R,open('/tmp/streets/water7.pkl','wb'));print(len(R),'done',sum(1 for v in R.values() if not v[0].is_empty),'with water',[ (k,round(v[0].area/1e6,2)) for k,v in list(R.items())[:18]])
