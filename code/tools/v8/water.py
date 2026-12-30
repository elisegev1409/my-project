# cuts the real coast, rivers and lakes around every city out of the open geo-maps files
import json,math,pickle,re,sys
from shapely.geometry import shape,box,Polygon,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
import shapely,numpy as np
N='/home/claude/osm/npm/'
src=open('/home/claude/work/app/data.js').read();i=src.index('const CITY=')+11;CITY=json.loads(src[i:src.index('];',i)+1].replace("'",'"').replace('"s ',"'s ").replace(',-.',',-0.').replace(',.',',0.').replace('[.','[0.'))
W=5200
def polys(f):
    d=json.load(open(f));gs=d['geometries'] if d['type']=='GeometryCollection' else [q['geometry'] for q in d.get('features',[])] or [d]
    for g in gs:
        if g['type']=='Polygon':yield g['coordinates']
        elif g['type']=='MultiPolygon':yield from g['coordinates']
        elif g['type']=='LineString':yield [g['coordinates']]
out={c[0]:{} for c in CITY}
B={c[0]:(c[8]-W/111320/math.cos(math.radians(c[7])),c[7]-W/110574,c[8]+W/111320/math.cos(math.radians(c[7])),c[7]+W/110574) for c in CITY}
for k in('lands','lakes','rivers'):
    n=0
    for rings in polys(N+k+'/package/map.geo.json'):
        r=np.array(rings[0],float)[:,:2];a,b=r.min(0);c_,d_=r.max(0);n+=1;p=None
        if len(r)<4:continue
        for name,(x0,y0,x1,y1) in B.items():
            if c_<x0 or a>x1 or d_<y0 or b>y1:continue
            if p is None:p=Polygon(r,[h for h in rings[1:] if len(h)>3])
            try:
                q=shapely.clip_by_rect(p,x0,y0,x1,y1)
                if not q.is_empty:out[name].setdefault(k,[]).append(q.buffer(0))
            except Exception as e:print(name,k,e)
    print(k,n,{c:len(v.get(k,[])) for c,v in out.items()},flush=True)
R={}
for c in CITY:
    n=c[0];la,lo=c[7],c[8];kx=111320*math.cos(math.radians(la));ky=110574;tf=lambda g:affinity.affine_transform(g,[kx,0,0,ky,-lo*kx,-la*ky])
    w=box(-W,-W,W,W);land=unary_union([tf(g) for g in out[n].get('lands',[])]) if out[n].get('lands') else None
    sea=w.difference(land) if land is not None else None
    wat=[g for g in [sea] if g is not None]+[tf(g) for k in('lakes','rivers') for g in out[n].get(k,[])]
    u=unary_union(wat) if wat else Polygon();R[n]=u.intersection(w);print(n,round(R[n].area/1e6,2),'km2 water')
pickle.dump(dict(water=R,city=CITY,W=W),open('/home/claude/osm/out/water.pkl','wb'))
