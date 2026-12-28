# real-world map data for the globe and the 18 cities, from Natural Earth (public domain)
import json, numpy as np, math, base64, zlib
from matplotlib.path import Path
G='/home/claude/geo/ne/geojson/';L=lambda f:json.load(open(G+f+'.geojson'))['features']
b64=lambda a:base64.b64encode(a.tobytes()).decode()
def polys(g):
    c=g['coordinates'];return [c] if g['type']=='Polygon' else c
ctry=L('ne_110m_admin_0_countries');P=[]
for i,f in enumerate(ctry):
    for p in polys(f['geometry']):P.append((i,Path(np.array(p[0])),[Path(np.array(h)) for h in p[1:]],np.array(p[0])))
N=17000;k=np.arange(N);y=1-2*(k+.5)/N;la=np.degrees(np.arcsin(y));lo=(k*math.degrees(math.pi*(3-5**.5)))%360-180
who=np.full(N,-1)
for i,pa,ho,a in P:
    m=(lo>=a[:,0].min())&(lo<=a[:,0].max())&(la>=a[:,1].min())&(la<=a[:,1].max())&(who<0);ix=np.where(m)[0]
    if len(ix):
        q=np.c_[lo[ix],la[ix]];r=pa.contains_points(q)
        for h in ho:r&=~h.contains_points(q)
        who[ix[r]]=i
ok=(who>=0)&(la>-60);dots=np.round(np.c_[lo[ok]*180,la[ok]*180]).astype(np.int16);di=who[ok].astype(np.uint8)
# borders, each shared line once
def simp(a,t):
    if len(a)<3:return a
    k=[0];
    for i in range(1,len(a)-1):
        if np.hypot(*(a[i]-a[k[-1]]))>t:k.append(i)
    return a[k+[len(a)-1]]
seg=set()
for _,_,_,a in P:
    q=np.round(a,2)
    for s,e in zip(q[:-1],q[1:]):
        if abs(s[0]-e[0])>90:continue
        t=tuple(sorted((tuple(s),tuple(e))));seg.add(t)
bd=np.round(np.array([[*s,*e] for s,e in seg])*180).astype(np.int16)
pl=L('ne_10m_populated_places_simple');pl=[p for p in pl if p['properties']['pop_max']>9e5];pc=np.array([[*p['geometry']['coordinates'][:2],p['properties']['pop_max']] for p in pl]);pc[:,2]=np.sqrt(pc[:,2]/3e7);places=np.round(np.c_[pc[:,:2]*180,np.minimum(1,pc[:,2])*30000]).astype(np.int16)
print('dots',len(dots),'borders',len(bd),'places',len(places))
C=[('Tel Aviv',32.072,34.782),('London',51.512,-.128),('New York',40.735,-73.985),('Los Angeles',34.06,-118.32),('São Paulo',-23.56,-46.655),('Mexico City',19.425,-99.17),('Paris',48.862,2.335),('Berlin',52.513,13.36),('Istanbul',41.03,28.985),('Lagos',6.47,3.40),('Nairobi',-1.275,36.80),('Cape Town',-33.92,18.42),('Mumbai',18.99,72.83),('Bangkok',13.755,100.53),('Jakarta',-6.20,106.81),('Seoul',37.545,126.985),('Tokyo',35.67,139.72),('Sydney',-33.88,151.21)]
land=L('ne_10m_land')+L('ne_10m_minor_islands');roads=L('ne_10m_roads');riv=L('ne_10m_rivers_lake_centerlines');lp=[np.array(r) for f in land for p in polys(f['geometry']) for r in p]
def lines(g):
    if not g:return []
    c=g['coordinates'];return [c] if g['type']=='LineString' else c if g['type']=='MultiLineString' else []
rl=[(np.array(l)[:,:2],f['properties'].get('scalerank') or 9) for f in roads for l in lines(f['geometry']) if len(l)>1];vl=[np.array(l)[:,:2] for f in riv for l in lines(f['geometry']) if len(l)>1]
R=17.;out=[]
def clip(a):   # keep the parts inside the window
    r=[];cur=[]
    for p,q in zip(a[:-1],a[1:]):
        d=q-p;t0,t1=0.,1.;ok=True
        for i in(0,1):
            for s in(-1,1):
                den=s*d[i];num=R-s*p[i]
                if abs(den)<1e-12:
                    if num<0:ok=False
                elif den>0:t1=min(t1,num/den)
                else:t0=max(t0,num/den)
        if ok and t0<t1:
            u,v=p+d*t0,p+d*t1
            if cur and np.hypot(*(cur[-1]-u))<1e-6:cur.append(v)
            else:
                if len(cur)>1:r.append(np.array(cur))
                cur=[u,v]
        elif cur:
            if len(cur)>1:r.append(np.array(cur))
            cur=[]
    if len(cur)>1:r.append(np.array(cur))
    return r
for n,la0,lo0 in C:
    kx,ky=111.32*math.cos(math.radians(la0)),110.57;loc=lambda a:np.c_[(a[:,0]-lo0)*kx,(a[:,1]-la0)*ky];near=lambda a:a[:,0].min()<lo0+.35 and a[:,0].max()>lo0-.35 and a[:,1].min()<la0+.25 and a[:,1].max()>la0-.25
    enc=lambda ls,t:[np.round(simp(x,t)*100).astype(int).ravel().tolist() for x in ls]
    co=[c for a in lp if near(a) for c in clip(loc(a))];rd=[c for a,s in rl if near(a) for c in clip(loc(a))];rv=[c for a in vl if near(a) for c in clip(loc(a))]
    # which cells of the window are land (64x64)
    g=(np.arange(64)+.5)/64*2*R-R;gx,gy=np.meshgrid(g,g);q=np.c_[gx.ravel()/kx+lo0,gy.ravel()/ky+la0];ins=np.zeros(len(q),bool)
    for f in land:
        for p in polys(f['geometry']):
            a=np.array(p[0])
            if near(a):
                r=Path(a).contains_points(q)
                for h in p[1:]:r&=~Path(np.array(h)).contains_points(q)
                ins|=r
    out.append(dict(c=enc(co,.12),r=enc(rd,.15),v=enc(rv,.15),l=base64.b64encode(np.packbits(ins,bitorder='little').tobytes()).decode()));print(n,'coast',len(co),'roads',len(rd),'rivers',len(rv),'land',round(ins.mean(),2))
s=f"// Natural Earth map data (public domain): land dots, borders, big cities, and the area around each of our cities\nconst GEO={json.dumps(dict(dots=b64(dots),di=b64(di),borders=b64(bd),places=b64(places),city=out),separators=(',',':'))};\n"
open('app/geo.js','w').write(s);print(len(s)//1024,'KB')
