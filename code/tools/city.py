# builds every city: real water, real main streets and parks, small streets grown between them in the pattern of that city, houses on every lot
import math,random,pickle,json,sys,zlib,base64,os
import numpy as np,shapely
from shapely.geometry import Polygon,MultiPolygon,LineString,MultiLineString,Point,box
from shapely.ops import unary_union,linemerge
from shapely.strtree import STRtree
from shapely import affinity
import streets
D=pickle.load(open('/home/claude/osm/out/water.pkl','rb'));CT=D['city'];W=2700;OUT='/home/claude/work/v5/app/people';WD={4:26,3:19,2:14,1:9,0:8}
def polys(g):
    if g.is_empty:return[]
    if g.geom_type=='Polygon':return[g]
    return[p for q in getattr(g,'geoms',[]) for p in polys(q)]
def lines(g):
    if g.is_empty:return[]
    if g.geom_type=='LineString':return[g]
    return[p for q in getattr(g,'geoms',[]) for p in lines(q)]
def smooth(p,n=2):
    for _ in range(n):
        q=[p[0]]
        for a,b in zip(p[:-1],p[1:]):q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        q.append(p[-1]);p=q
    return p
def obb(p):
    r=p.minimum_rotated_rectangle
    if r.geom_type!='Polygon':return None
    c=list(r.exterior.coords);a=math.hypot(c[1][0]-c[0][0],c[1][1]-c[0][1]);b=math.hypot(c[2][0]-c[1][0],c[2][1]-c[1][1]);t=math.atan2(c[1][1]-c[0][1],c[1][0]-c[0][0])
    m=((c[0][0]+c[2][0])/2,(c[0][1]+c[2][1])/2)
    return(m,a,b,t) if a>=b else(m,b,a,t+math.pi/2)
def make(ci):
    name=CT[ci][0];S=streets.S[name];rn=random.Random(ci*7+3);la,lo=S['lat'],S['lon'];kx=111320*math.cos(math.radians(la));ky=110574
    xy=lambda q:((q[1]-lo)*kx,(q[0]-la)*ky);win=box(-W,-W,W,W);wl=[]
    for wd,p in streets.WATER[name]:
        q=[xy(t) for t in p]
        if wd:wl.append(LineString(smooth(q,3) if len(q)>2 else q).buffer(wd/2,quad_segs=6))
        else:
            # round the coast a little, but keep the far corners
            g=Polygon(q).buffer(0);wl.append(g.buffer(-26).buffer(52).buffer(-26))
    water=unary_union(wl).intersection(win).buffer(0) if wl else Polygon()
    ang,bl,bw,irr,hc,ho,roof=S['pat'];ang=math.radians(90-ang) if name in('New York',) else math.radians(-ang)
    main=[]
    for n,c,p in S['roads']:
        l=LineString(smooth([xy(q) for q in p],2 if len(p)>2 else 0)).intersection(win)
        for q in lines(l):
            if q.length>30:main.append((q,c,n))
    parks=[]
    for n,a,b,w,h,t in S['parks']:
        g=affinity.translate(affinity.rotate(box(-w/2,-h/2,w/2,h/2).buffer(-min(w,h)*.12).buffer(min(w,h)*.12),-t),*xy((a,b))).intersection(win).difference(water.buffer(6));parks.append((n,g))
    wide=unary_union([l.buffer(WD[c]/2,cap_style=2) for l,c,_ in main]);pk=unary_union([g for _,g in parks]).difference(unary_union([l.buffer(WD[c]/2+2) for l,c,_ in main if c>=2] or [Point(0,0)]))
    land=win.difference(water.buffer(5)).buffer(0);left=land.difference(wide).difference(pk.buffer(7));small=[];blocks=[]
    grid=irr<.1
    if grid:
        co,si=math.cos(ang),math.sin(ang);L=W*1.6;av=[];ref=xy({'New York':(40.7359,-73.9905),'Los Angeles':(34.0836,-118.3617)}[name]);u0=ref[0]*co+ref[1]*si;v0=-ref[0]*si+ref[1]*co
        for k in range(-80,81):
            for d,sp in((0,bl),(1,bw)):
                q=k*sp+(u0 if d==0 else v0)
                if abs(q)>L:continue
                a=(q*co-L*-si*-1*0,0)
                if d==0:av.append(LineString([(q*co+L*si,q*si-L*co),(q*co-L*si,q*si+L*co)]))
                else:av.append(LineString([(-q*si-L*co,q*co-L*si),(-q*si+L*co,q*co+L*si)]))
        cut=left.buffer(6)
        for l in av:
            for q in lines(l.intersection(cut)):
                if q.length>45:small.append(q)
        near=unary_union([l.buffer(24) for l,c,_ in main]);keep=[]
        for q in small:
            # a small street right next to a main one would be the same street twice
            for z in lines(q.difference(near)):
                if z.length>40:
                    m=q.intersection(z.buffer(30));keep+=[t for t in lines(m) if t.length>40]
        blocks=polys(left.difference(unary_union([q.buffer(WD[0]/2,cap_style=2) for q in keep])));small=[LineString([(a[0]+(a[0]-b[0])/q.length*15,a[1]+(a[1]-b[1])/q.length*15),(b[0]+(b[0]-a[0])/q.length*15,b[1]+(b[1]-a[1])/q.length*15)]) for q in keep for a,b in[(q.coords[0],q.coords[-1])]]
    else:
        st=[(p,0) for p in polys(left)]
        while st:
            p,dp=st.pop()
            if p.area<260:continue
            o=obb(p)
            if not o:continue
            m,L_,W_,t=o
            r=math.hypot(*m)/W;sc=1+.55*max(0,r-.35)
            if irr<.55 and p.area>bl*bw*2.2:
                # keep to the grid of the city while the piece is big
                d=(t-ang+math.pi/4)%(math.pi/2)-math.pi/4
                if abs(d)>math.radians(14) or rn.random()<.75:
                    q=affinity.rotate(p,-math.degrees(ang),origin=(0,0));x0,y0,x1,y1=q.bounds;cx,cy=(x0+x1)/2,(y0+y1)/2;L_,W_,t=(x1-x0,y1-y0,ang) if x1-x0>=y1-y0 else(y1-y0,x1-x0,ang+math.pi/2);m=(cx*math.cos(ang)-cy*math.sin(ang),cx*math.sin(ang)+cy*math.cos(ang))
            if (L_<=1.45*bl*sc and W_<=1.55*bw*sc) or dp>26:blocks.append(p);continue
            along=W_>1.55*bw*sc and L_<=1.45*bl*sc*1.4
            if L_>1.45*bl*sc and not along:f=.5+rn.uniform(-.16,.16)*min(1,irr+.25);a=t;half=W_;off=(f-.5)*L_
            else:f=.5+rn.uniform(-.12,.12)*min(1,irr+.25);a=t+math.pi/2;half=L_;off=(f-.5)*W_
            c=(m[0]+math.cos(a)*off,m[1]+math.sin(a)*off);b=a+math.pi/2+rn.uniform(-.10,.10)*irr;R=half*1.2+60;bend=rn.uniform(-1,1)*irr*min(16,half*.05)
            pts=[(c[0]+math.cos(b)*s*R+math.cos(a)*bend*(1-abs(s)),c[1]+math.sin(b)*s*R+math.sin(a)*bend*(1-abs(s))) for s in(-1,-.5,0,.5,1)]
            l=LineString(pts);seg=[q for q in lines(l.intersection(p)) if q.length>18]
            if not seg:blocks.append(p);continue
            w=WD[0] if rn.random()<.8 else 10
            pc=polys(p.difference(unary_union([q.buffer(w/2,cap_style=3) for q in seg])))
            for q in seg:
                x=list(q.coords);e=15
                def ext(a_,b_):d=math.hypot(a_[0]-b_[0],a_[1]-b_[1]) or 1;return(a_[0]+(a_[0]-b_[0])/d*e,a_[1]+(a_[1]-b_[1])/d*e)
                small.append(LineString([ext(x[0],x[1])]+x+[ext(x[-1],x[-2])]))
            st+=[(q,dp+1) for q in pc]
    # one network out of all lines, without loose ends
    al=[(l,c) for l,c,_ in main]+[(l,0) for l in small];net=unary_union([l for l,_ in al]);tr=STRtree([l for l,_ in al]);nid={};nodes=[];edges=[]
    def N(p):
        k=(round(p[0]/2),round(p[1]/2))
        if k not in nid:nid[k]=len(nodes);nodes.append(p)
        return nid[k]
    raw=[]
    for l in lines(net):
        l=l.simplify(1.2);md=l.interpolate(.5,normalized=True);i=[j for j in tr.query(md.buffer(1.5)) if al[j][0].distance(md)<1.2];c=max([al[j][1] for j in i] or [0]);raw.append((l,c))
    deg={}
    for l,c in raw:
        for p in(l.coords[0],l.coords[-1]):k=(round(p[0]/2),round(p[1]/2));deg[k]=deg.get(k,0)+1
    for _ in range(2):
        k2=[]
        for l,c in raw:
            a,b=[(round(p[0]/2),round(p[1]/2)) for p in(l.coords[0],l.coords[-1])]
            if l.length<19 and c<3 and(deg[a]==1 or deg[b]==1):deg[a]-=1;deg[b]-=1;continue
            k2.append((l,c))
        raw=k2
    for l,c in raw:
        q=[N(p) for p in l.coords]
        for a,b in zip(q[:-1],q[1:]):
            if a!=b:edges.append((a,b,c))
    # biggest connected part only
    par=list(range(len(nodes)))
    def fd(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    for a,b,_ in edges:par[fd(a)]=fd(b)
    cnt={}
    for i in range(len(nodes)):cnt[fd(i)]=cnt.get(fd(i),0)+1
    big=max(cnt,key=cnt.get);ok=[fd(i)==big for i in range(len(nodes))];re={};nn=[]
    for i,p in enumerate(nodes):
        if ok[i]:re[i]=len(nn);nn.append(p)
    edges=[(re[a],re[b],c) for a,b,c in edges if ok[a]];nodes=nn
    # houses
    B=[];sp=[xy((a,b)) for _,a,b in S['shops']];lm=[xy((a,b)) for _,a,b,_,_ in S['marks']]
    blocks=[z for p in blocks for z in polys(p.buffer(-.5).buffer(.5)) if z.area>150]
    for p in blocks:
        q=p.buffer(-2.6)
        for g in polys(q):
            o=obb(g)
            if not o or g.area<90:continue
            m,L_,W_,t=o;r=math.hypot(*m);co,si=math.cos(t),math.sin(t);core=math.exp(-(r/1150)**2);lw=rn.uniform(15,23)*(1+.6*(1-core));rows=1 if W_<30 else 2 if W_<78 else 3;n=max(1,round(L_/lw))
            for j in range(rows):
                for i in range(n):
                    if rows==3 and j==1 and rn.random()<.55:continue
                    u0,u1=-L_/2+L_*i/n,-L_/2+L_*(i+1)/n;v0,v1=-W_/2+W_*j/rows,-W_/2+W_*(j+1)/rows
                    if rows==2:
                        dpt=min(W_/2,rn.uniform(12,17)+W_*.08);(v0,v1)=(-W_/2,-W_/2+dpt) if j==0 else(W_/2-dpt,W_/2)
                    cell=Polygon([(m[0]+u*co-v*si,m[1]+u*si+v*co) for u,v in((u0,v0),(u1,v0),(u1,v1),(u0,v1))]);z=cell.intersection(g)
                    if z.is_empty or z.area<70:continue
                    f=z.area/cell.area
                    if f<.97:
                        z=max(polys(z),key=lambda k:k.area,default=None)
                        if z is None or z.area<70:continue
                        o2=obb(z);
                        if not o2:continue
                        (cx,cy),a_,b_,tt=o2;k=math.sqrt(min(1,z.area/(a_*b_)))
                        if k<.72:continue
                        a_*=k*.96;b_*=k*.96
                    else:cx,cy=m[0]+(u0+u1)/2*co-(v0+v1)/2*si,m[1]+(u0+u1)/2*si+(v0+v1)/2*co;a_,b_,tt=u1-u0,v1-v0,t
                    if a_<5 or b_<5 or any(math.hypot(cx-x,cy-y)<(45 if S['marks'][i2][4]!='b' else 32) for i2,(x,y) in enumerate(lm)):continue
                    h=ho+(hc-ho)*core;h*=rn.uniform(.62,1.35);tw=0
                    if roof in('tower',) and rn.random()<.05+.16*core or roof not in('tower','low') and rn.random()<.006+.012*core or roof=='low' and rn.random()<.01+.02*core:h*=rn.uniform(1.7,3.6 if roof=='tower' else 2.6);tw=1
                    gap=.35 if roof in('zinc','pitch','tile') and not tw else 1.2;kind=1 if roof in('pitch','tile','zinc') and not tw and rn.random()<(.85 if roof!='zinc' else .95) and max(a_,b_)<46 else 0
                    B.append((cx,cy,max(4,a_-gap),max(4,b_-gap),tt%math.pi,min(h,330),kind,rn.randrange(256)))
    # trees
    T=[];wt=shapely.prepared.prep(water.buffer(4))
    for l,c,_ in main:
        if c>=2:
            s=6
            while s<l.length-6:
                p=l.interpolate(s);q=l.interpolate(s+1);dx,dy=q.x-p.x,q.y-p.y;w=WD[c]/2+1.6
                for sg in(-1,1):
                    if rn.random()<.62:
                        a=(p.x-dy*sg*w,p.y+dx*sg*w)
                        if not wt.contains(Point(a)):T.append((*a,rn.uniform(.75,1.15)))
                s+=13+rn.random()*7
    for n_,g in parks:
        g=g.intersection(pk) if not g.is_empty else g
        if g.is_empty:continue
        x0,y0,x1,y1=g.bounds;pr=shapely.prepared.prep(g.buffer(-5));k=int(min(420,g.area/420))
        for _ in range(k*2):
            a=(rn.uniform(x0,x1),rn.uniform(y0,y1))
            if pr.contains(Point(a)):T.append((*a,rn.uniform(.9,1.7)))
    return dict(name=name,water=water,parks=pk,blocks=blocks,nodes=nodes,edges=edges,B=B,T=T,main=main,S=S,xy=xy,ci=ci,roof=roof,sp=sp,lm=lm)
def rings(g,tol):
    R=[]
    for p in polys(g):
        p=p.simplify(tol)
        if p.is_empty or p.geom_type!='Polygon':continue
        R.append([list(p.exterior.coords)[:-1]]+[list(h.coords)[:-1] for h in p.interiors if Polygon(h).area>40])
    return R
def pack(c):
    q=lambda a,k=10:np.clip(np.round(np.array(a,float)*k),-32767,32767).astype(np.int16);S=c['S'];pt=[];rg=[]
    def add(R):
        s=len(rg)
        for poly in R:
            for j,r in enumerate(poly):rg.append((len(r),1 if j else 0));pt.extend(r)
        return[s,len(rg)]
    g=dict(w=add(rings(c['water'],2.5)),p=add(rings(c['parks'],2)),b=add(rings(MultiPolygon([p for p in c['blocks'] if p.geom_type=='Polygon']) if 0 else unary_union([]),2)))
    s=len(rg)
    for p in c['blocks']:
        r=list(p.simplify(1.5).exterior.coords)[:-1]
        if len(r)>=3:rg.append((len(r),0));pt.extend(r)
    g['b']=[s,len(rg)];B=c['B'];cols=[np.array([b[k] for b in B]) for k in range(8)]
    seen={};names=[]
    for l,cl,n in c['main']:
        l2=l.simplify(6);
        if n in seen:continue
        seen[n]=1;names.append([n,cl,[[round(x),round(y)] for x,y in l2.coords]])
    head=dict(n=c['name'],la=S['lat'],lo=S['lon'],g=g,np=len(pt),nr=len(rg),nn=len(c['nodes']),ne=len(c['edges']),nb=len(B),nt=len(c['T']),names=names,parks=[[n,*[round(v) for v in c['xy']((a,b))]] for n,a,b,*_ in S['parks']],marks=[[n,*[round(v) for v in c['xy']((a,b))],h,k] for n,a,b,h,k in S['marks']],shops=[[n,*[round(v,1) for v in c['xy']((a,b))]] for n,a,b in S['shops']],roof=c['roof'])
    from pack import blob
    arr=[q(pt),np.array([[a,b] for a,b in rg],np.uint16),q(c['nodes']),np.array([(a,b) for a,b,_ in c['edges']],np.uint16),np.array([k for *_,k in c['edges']],np.uint8),q(np.stack([cols[0],cols[1]],1)),np.stack([np.round(cols[2]*4),np.round(cols[3]*4),np.round(cols[4]/math.pi*65535),np.round(cols[5]*20)],1).astype(np.uint16),np.stack([cols[6],cols[7]],1).astype(np.uint8),q([(x,y) for x,y,_ in c['T']]),np.array([min(255,int(s*120)) for *_,s in c['T']],np.uint8)]
    s=blob(head,arr);open(f"{OUT}/c{c['ci']}.js",'w').write(f"PACK['c{c['ci']}']='{s}'");return len(s)
if __name__=='__main__':
    import time
    from PIL import Image,ImageDraw
    ids=[int(x) for x in sys.argv[1:]] or range(18)
    for i in ids:
        t=time.time();c=make(i);n=pack(c);print(i,c['name'],'blocks',len(c['blocks']),'nodes',len(c['nodes']),'edges',len(c['edges']),'houses',len(c['B']),'trees',len(c['T']),n//1024,'KB',round(time.time()-t),'s',flush=True)
        s=900;k=s/2/W;im=Image.new('RGB',(s,s),'#f1ece3');d=ImageDraw.Draw(im);P=lambda p:(s/2+p[0]*k,s/2-p[1]*k)
        for p in c['blocks']:d.polygon([P(q) for q in p.exterior.coords],fill='#ffffff')
        for p in polys(c['parks']):d.polygon([P(q) for q in p.exterior.coords],fill='#a9d68a')
        for p in polys(c['water']):
            d.polygon([P(q) for q in p.exterior.coords],fill='#6fc7e8')
            for h in p.interiors:d.polygon([P(q) for q in h.coords],fill='#f1ece3')
        for x,y,a,b,t_,h,*_ in c['B']:
            co,si=math.cos(t_),math.sin(t_);v=int(max(60,205-h*1.5));d.polygon([P((x+u*co-w*si,y+u*si+w*co)) for u,w in((-a/2,-b/2),(a/2,-b/2),(a/2,b/2),(-a/2,b/2))],fill=(v,v-8,v-14))
        for a,b,cl in c['edges']:
            if cl:d.line([P(c['nodes'][a]),P(c['nodes'][b])],fill=['#ddd','#ffb03b','#ff8a3d','#ff5d73','#8a5cff'][cl],width=[1,2,2,3,4][cl])
        for x,y in c['sp']:q=P((x,y));d.ellipse((q[0]-5,q[1]-5,q[0]+5,q[1]+5),fill='#0a0')
        d.text((8,8),c['name'],fill='#000');im.save(f'/home/claude/osm/out/{i}.png')
