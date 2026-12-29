# real streets for our cities. takes the cut-out of the open street collection, finds out which street is which (names of the big ones),
# guesses how big every street is from how far it goes, adds water, parks and known buildings, and packs it like Tel Aviv. the houses are built in the phone
import sys,re,json,struct,base64,zlib,math,heapq,random
sys.path.insert(0,'/home/claude/work/v7/tools')
import numpy as np
from shapely.geometry import Polygon,MultiPolygon,LineString,Point,box
from shapely.ops import unary_union,polygonize
from shapely.strtree import STRtree
import shapely
APP='/home/claude/work/v7/app/people/';OLD='/home/claude/work/v6/app/people/';Q=4;KC={0:7,1:8,2:10,3:12,4:16}
def polys(g):
    if g.is_empty:return[]
    if g.geom_type=='Polygon':return[g]
    return[p for q in getattr(g,'geoms',[]) for p in polys(q)]
def load(f):
    b=open(f,'rb').read();N,M=struct.unpack('<ii',b[:8]);P=np.frombuffer(b,'<f4',N*2,8).reshape(-1,2).astype(float);o=8+N*8;W=[]
    for _ in range(M):n=struct.unpack('<i',b[o:o+4])[0];W.append(np.frombuffer(b,'<i4',n,o+4).tolist());o+=4+4*n
    return P,W
def old(i):
    s=open(f'{OLD}c{i}.js').read();m=re.search(r"='([^']+)'",s);u=zlib.decompress(base64.b64decode(m.group(1)),-15);n=struct.unpack('<I',u[:4])[0];h=json.loads(u[4:4+n]);o=4+n
    def take(dt,c):
        nonlocal o
        a=np.frombuffer(u,dt,c,o);o+=a.nbytes;o+=(4-o%4)%4;return a
    pt=take('<i2',h['np']*2).reshape(-1,2)/10;rg=take('<u2',h['nr']*2).reshape(-1,2);nd=take('<i2',h['nn']*2).reshape(-1,2)/10;ed=take('<u2',h['ne']*2).reshape(-1,2);ec=take('u1',h['ne'])
    def ps(ab):
        a,b=ab;p0=int(rg[:a,0].sum());R=[];r=a
        while r<b:
            rs=[]
            while True:
                c=int(rg[r,0]);rs.append([tuple(v) for v in pt[p0:p0+c]]);p0+=c;r+=1
                if not(r<b and rg[r-1,1]):break
            if len(rs[0])>2:R.append(Polygon(rs[0],[x for x in rs[1:] if len(x)>2]).buffer(0))
        return unary_union(R) if R else Polygon()
    return h,ps(h['g']['w']),ps(h['g']['p']),nd,ed,ec
def plen(p):return float(np.hypot(*np.diff(p,axis=0).T).sum())
def network(P,W,W0):
    # the same point used twice is where streets meet
    P=np.round(P*Q)/Q;use=np.zeros(len(P),int)
    for w in W:
        for k,v in enumerate(w):use[v]+=1 if 0<k<len(w)-1 else 1
    out=[]
    for w in W:
        w=[v for k,v in enumerate(w) if k==0 or v!=w[k-1]]
        if len(w)<2:continue
        keep=[0]
        cut=[k for k in range(len(w)) if k in(0,len(w)-1) or use[w[k]]>1]
        for a,b in zip(cut[:-1],cut[1:]):
            if b-a>1:
                l=LineString(P[w[a:b+1]]).simplify(.75);s={tuple(c) for c in l.coords};keep+=[k for k in range(a+1,b) if tuple(P[w[k]]) in s]
            keep.append(b)
        q=[w[k] for k in keep];
        if len(q)>1:out.append(q)
    return P,out,use
def prune(P,W,use,lim=20,rounds=2):
    for _ in range(rounds):
        deg={}
        for w in W:
            for k,v in enumerate(w):deg[v]=deg.get(v,0)+(1 if k in(0,len(w)-1) else 2)
        n=[]
        for w in W:
            e=(deg[w[0]]==1 and np.abs(P[w[0]]).max()<W0-2)+(deg[w[-1]]==1 and np.abs(P[w[-1]]).max()<W0-2)
            if e and plen(P[w])<lim*(1 if e==1 else 2.5):continue
            n.append(w)
        if len(n)==len(W):break
        W=n
    return W
W0=3000
def strokes(P,W):
    # pieces that go on straight belong to one street
    E={};par=list(range(len(W)))
    def f(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    for i,w in enumerate(W):
        for e in(0,1):
            a=w[0] if e==0 else w[-1];k=1
            p=P[w] if e==0 else P[w[::-1]];d=0
            while k<len(p)-1 and np.hypot(*(p[k]-p[0]))<14:k+=1
            t=p[k]-p[0];E.setdefault(a,[]).append((i,t/(np.hypot(*t)+1e-9)))
    for v,l in E.items():
        if len(l)<2:continue
        c=[]
        for x in range(len(l)):
            for y in range(x+1,len(l)):
                if l[x][0]!=l[y][0]:c.append((float(l[x][1]@l[y][1]),x,y))
        c.sort();u=set()
        for d,x,y in c:
            if d>-.87:break
            if x in u or y in u:continue
            u|={x,y};par[f(l[x][0])]=f(l[y][0])
    L=np.array([plen(P[w]) for w in W]);S={}
    for i in range(len(W)):S[f(i)]=S.get(f(i),0)+L[i]
    return L,np.array([S[f(i)] for i in range(len(W))]),[f(i) for i in range(len(W))]
def match(P,W,SL,names):
    # the hand-drawn line of a big street finds the real street next to it
    use={}
    for w in W:
        for k,v in enumerate(w):use[v]=use.get(v,0)+(1 if k in(0,len(w)-1) else 2)
    G={};seg=[]
    for i,w in enumerate(W):
        c=[k for k in range(len(w)) if k in(0,len(w)-1) or use[w[k]]>2]
        for a,b in zip(c[:-1],c[1:]):seg.append((w[a],w[b],i,P[w[a:b+1]]))
    for s,(a,b,i,p) in enumerate(seg):G.setdefault(a,[]).append((b,s));G.setdefault(b,[]).append((a,s))
    nodes=list(G);NP=P[nodes];res={}
    for name,c,pl in names:
        l=LineString(pl) if len(pl)>1 else None
        if l is None or l.length<60:continue
        near=[s for s in range(len(seg)) if abs(seg[s][3][0][0])<=1e9];cost={}
        def cs(s):
            if s in cost:return cost[s]
            p=seg[s][3];L=plen(p);q=LineString(p);d=np.mean([l.distance(q.interpolate(t,normalized=True)) for t in(.1,.5,.9)]);k=SL[seg[s][2]];cost[s]=(L*(1+(d/26)**2)*(1 if k>1800 else 1.3 if k>900 else 1.9 if k>400 else 3 if c<3 else 5),d,L);return cost[s]
        a,b=np.array(pl[0]),np.array(pl[-1]);H=[];D={}
        for v,p in zip(nodes,NP):
            d=np.hypot(*(p-a))
            if d<130:D[v]=(d/26)**2*30;heapq.heappush(H,(D[v],v))
        prev={};end=None;done=set();be=1e18
        while H:
            d,v=heapq.heappop(H)
            if v in done:continue
            done.add(v);e=np.hypot(*(P[v]-b))
            if d>be:break
            if e<130 and d+(e/26)**2*30<be:be=d+(e/26)**2*30;end=v
            for u,s in G[v]:
                k,dd,L=cs(s)
                if dd>190 or u in done:continue
                n=d+k
                if n<D.get(u,1e18):D[u]=n;prev[u]=(v,s);heapq.heappush(H,(n,u))
        if end is None:continue
        path=[];v=end
        while v in prev:v,s=prev[v];path.append(s)
        if not path:continue
        T=sum(cs(s)[2] for s in path);md=sum(cs(s)[1]*cs(s)[2] for s in path)/T
        if md<62 and .55<T/l.length<1.7:res[name]=(c,path[::-1],md,T)
    return seg,res
def wet(P,W,rough,W1,near,small,thin):
    # the open water files are rough, the streets are exact: water is where the rough file says water AND where no street runs. the streets draw the shore
    import cv2
    C=8.;n=int(2*W1/C);g=np.zeros((n,n),np.uint8);tr=lambda p:np.round((np.asarray(p)+W1)/C-.5).astype(np.int32)
    if rough.is_empty:return Polygon()
    for w in W:cv2.polylines(g,[tr(P[w])],False,1,1)
    r=np.zeros((n,n),np.uint8)
    for p in polys(rough):
        cv2.fillPoly(r,[tr(p.exterior.coords)],1)
        for q in p.interiors:cv2.fillPoly(r,[tr(q.coords)],0)
    k,lb,st,_=cv2.connectedComponentsWithStats((g==0).astype(np.uint8),connectivity=4);dt=cv2.distanceTransform((g==0).astype(np.uint8),cv2.DIST_L2,5)*C
    ov=np.bincount(lb.ravel(),r.ravel(),k);ar=np.bincount(lb.ravel(),minlength=k);mx=np.zeros(k);np.maximum.at(mx,lb.ravel(),dt.ravel());ok=(ov/np.maximum(ar,1)>.5)&(ar*C*C>small)&(mx>thin)
    # a big open area that is only partly water (a beach, a harbour) keeps the part the file knows
    part=(ov*C*C>small*1.5)&(mx>thin)&~ok;ok[0]=part[0]=False;fr=cv2.dilate(r,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(near/C)+1,)*2));m=((ok[lb]&(fr>0))|(part[lb]&(r>0))).astype(np.uint8)
    if not m.any():return Polygon()
    m=cv2.copyMakeBorder(m,8,8,8,8,cv2.BORDER_REPLICATE);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)));d=cv2.distanceTransform(m,cv2.DIST_L2,5)*C;m=(d>15).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)));big=cv2.resize(m*255,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR);big=(cv2.GaussianBlur(big,(0,0),2.2)>127).astype(np.uint8)
    cs,hi=cv2.findContours(big,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE);out=[]
    if hi is None:return Polygon()
    mt=lambda c:[((x+.5)/2*C-8*C-W1,(y+.5)/2*C-8*C-W1) for x,y in cv2.approxPolyDP(c,1.1,True)[:,0]]
    for q,c in enumerate(cs):
        if hi[0][q][3]>=0 or cv2.contourArea(c)*C*C/4<4000:continue
        a=mt(c)
        if len(a)<3:continue
        hs=[];j=hi[0][q][2]
        while j>=0:
            b=mt(cs[j])
            if len(b)>2 and cv2.contourArea(cs[j])*C*C/4>900:hs.append(b)
            j=hi[0][j][0]
        out.append(Polygon(a,hs).buffer(0))
    return unary_union(out).intersection(box(-W1-60,-W1-60,W1+60,W1+60)).buffer(0) if out else Polygon()
def build(i,f,h,water,parks,names,extra=None,W1=3000,log=True,auto=True,nm=True,rough=None):
    global W0
    W0=W1;P,W=load(f);P,W,use=network(P,W,W0);n0=len(W)
    if extra:
        # where the collection has a hole, the sketch stays
        P,W=extra(P,W)
    if rough:water=wet(P,W,water,W1,*rough);parks=parks.difference(water.buffer(3)) if not parks.is_empty and not water.is_empty else parks
    W=prune(P,W,use);L,SL,_=strokes(P,W);wc=np.full(len(W),7);tot=L.sum();so=np.argsort(-SL);cu=np.cumsum(L[so])/tot;lim=lambda f,m:max(m,SL[so[min(len(so)-1,int(np.searchsorted(cu,f)))]]);t12,t10=lim(.075,1500),lim(.22,800);wc[SL>=t10]=10;wc[SL>=t12]=12;wn=np.zeros(len(W),int);NM=[''];path={}
    deg={}
    for w in W:
        for k,v in enumerate(w):deg[v]=deg.get(v,0)+(1 if k in(0,len(w)-1) else 2)
    for q,w in enumerate(W):
        dead=deg[w[0]]==1 or deg[w[-1]]==1
        if SL[q]<90 and dead or L[q]<34 and SL[q]<120:wc[q]=5
        elif SL[q]<170:wc[q]=6 if dead else 7
    if extra and getattr(extra,'keys',None):
        cls={tuple(w):c for w,c in zip(extra.w2,extra.c)}
        for q,w in enumerate(W):
            if tuple(w) in cls:wc[q]=cls[tuple(w)]
    lab=[]
    if nm and names:
        seg,res=match(P,W,SL,names);won=np.zeros(len(W));lines=[]
        for name,(c,pt,md,T) in res.items():
            NM.append(name);k=len(NM)-1;on={}
            for s in pt:on[seg[s][2]]=on.get(seg[s][2],0)+plen(seg[s][3])
            xy=[]
            for s in pt:
                p=seg[s][3];
                if xy and np.hypot(*(np.array(xy[-1])-p[0]))>np.hypot(*(np.array(xy[-1])-p[-1])):p=p[::-1]
                elif not xy and len(pt)>1:
                    n=seg[pt[1]][3]
                    if min(np.hypot(*(p[0]-n[0])),np.hypot(*(p[0]-n[-1])))<min(np.hypot(*(p[-1]-n[0])),np.hypot(*(p[-1]-n[-1]))):p=p[::-1]
                xy+=[tuple(v) for v in p]
            ln=LineString(xy).simplify(5);lab.append([name,c,[[round(x),round(y)] for x,y in ln.coords]]);lines.append((LineString(xy),k,c))
            for q,l in on.items():
                if l>.45*L[q] and l>won[q] and (SL[q]>330 or c<3):won[q]=l;wn[q]=k;wc[q]=KC[c]
        # the other side of a wide street
        tr=STRtree([l for l,_,_ in lines])
        for q,w in enumerate(W):
            if wn[q] or L[q]<40 or SL[q]<250:continue
            g=LineString(P[w]);pp=[g.interpolate(t,normalized=True) for t in(.08,.3,.5,.7,.92)]
            for j in tr.query(g.buffer(34)):
                l,k,c=lines[j]
                if c>=2 and max(l.distance(p) for p in pp)<34 and abs(plen(P[w])-abs(l.project(pp[-1])-l.project(pp[0]))/.84)<.25*L[q]:wn[q]=k;wc[q]=KC[c];break
        if log:print('  names',len(res),'of',len(names),'middle distance',round(np.mean([r[2] for r in res.values()]),1) if res else '-','lost',[n for n,_,_ in names if n not in res][:8])
    if extra and getattr(extra,'keys',None):
        sk={tuple(w) for w in extra.w2};got={l[0] for l in lab};ls=[(n,c,LineString(pl)) for n,c,pl in names if n not in got and len(pl)>1]
        for q,w in enumerate(W):
            if tuple(w) in sk and not wn[q] and wc[q]>=8:
                m=LineString(P[w]).interpolate(.5,normalized=True)
                for n,c,l in ls:
                    if l.distance(m)<14:
                        if n not in NM:NM.append(n)
                        wn[q]=NM.index(n);break
    # two lines next to each other that go against each other: a street with two sides
    big=[q for q in range(len(W)) if wc[q]>=10 and L[q]>25];tr=STRtree([LineString(P[W[q]]) for q in big]);wf=np.zeros(len(W),int)
    for a,q in enumerate(big):
        g=LineString(P[W[q]]);hit=0
        for t in(.2,.5,.8):
            p=g.interpolate(t,normalized=True);d=g.interpolate(min(1,t+.05),normalized=True);dx,dy=d.x-p.x,d.y-p.y;m=math.hypot(dx,dy) or 1
            for j in tr.query(p.buffer(30)):
                if j==a:continue
                o=LineString(P[W[big[j]]]);s=o.project(p);z=o.interpolate(s)
                if not 4<p.distance(z)<30:continue
                e=o.interpolate(min(o.length,s+4));b=o.interpolate(max(0,s-4));ex,ey=e.x-b.x,e.y-b.y;n=math.hypot(ex,ey) or 1
                if (dx*ex+dy*ey)/m/n<-.93:hit+=1;break
        if hit>=2:wf[q]=1
    for q in range(len(W)):
        # long and hardly any crossings: a motorway
        if wn[q]==0 and wc[q]==12:pass
    if not water.is_empty:
        wp=shapely.prepared.prep(water)
        for q,w in enumerate(W):
            g=LineString(P[w])
            if wp.intersects(g) and g.intersection(water).length>.5*g.length:wf[q]|=4
    # big places without any street are green
    pk=[p for p in polys(parks) if p.area>1500]
    if auto:
        net=unary_union([LineString(P[w]) for w in W]);known=unary_union(pk+polys(water)) if pk or not water.is_empty else Polygon()
        for f_ in polygonize(net):
            if f_.area<70000:continue
            c=f_.buffer(-46)
            if c.is_empty or c.area<26000:continue
            c=c.buffer(26).difference(known)
            for z in polys(c):
                if z.area>42000 and z.buffer(-45).area>6000:pk.append(z.simplify(4))
    R=[]
    for k,l in((0,polys(water)),(1,pk)):
        for p in l:
            p=p.simplify(1.6)
            for p in polys(p.buffer(0)):
                if p.area<900:continue
                R.append((k,list(p.exterior.coords)[:-1]))
                for q in p.interiors:
                    if Polygon(q).area>400:R.append((2,list(q.coords)[:-1]))
    if log:print('  ways',n0,'->',len(W),'points',sum(len(w) for w in W),'km',round(L.sum()/1000),'classes',{int(c):int((wc==c).sum()) for c in np.unique(wc)},'two-sided',int((wf&1).sum()),'rings',len(R))
    return dict(P=P,W=W,wc=wc,wn=wn,wf=wf,NM=NM,lab=lab,R=R)
def pack(key,c,h,out=None):
    def dl(l,k):
        a=[]
        for q in l:
            x=(0,0)
            for p in q:v=(round(p[0]*k),round(p[1]*k));a+=[v[0]-x[0],v[1]-x[1]];x=v
        return np.array(a,'<i2')
    W=[c['P'][w] for w in c['W']];o=np.lexsort((np.arange(len(W)),))
    A=[('wc',c['wc'].astype('u1')),('wf',c['wf'].astype('u1')),('ws',np.zeros(len(W),'u1')),('wn',c['wn'].astype('<u2')),('wl',np.array([len(w) for w in W],'<u2')),('wp',dl(W,Q)),('rk',np.array([k for k,_ in c['R']],'u1')),('rl',np.array([len(r) for _,r in c['R']],'<u2')),('rp',dl([r for _,r in c['R']],2))]
    hd={'n':c['NM'],'a':[[k,a.dtype.str,len(a)] for k,a in A],'h':h};hj=json.dumps(hd,ensure_ascii=False,separators=(',',':')).encode();hj+=b' '*((4-(len(hj)+4)%4)%4);b=struct.pack('<I',len(hj))+hj
    for k,a in A:b+=a.tobytes();b+=b'\0'*((4-len(b)%4)%4)
    z=zlib.compressobj(9,zlib.DEFLATED,-15);s=base64.b64encode(z.compress(b)+z.flush()).decode()
    if out!=0:open(f'{APP}{key}.js','w').write(f"// streets: © OpenStreetMap contributors, ODbL\nPACK['{key}']='{s}'")
    return s
def hole(o):
    # keeps the sketched streets where no real one is known
    h,water,parks,nd,ed,ec=o
    def f(P,W):
        import cv2
        n=240;g=np.ones((n,n),np.uint8)
        for w in W:
            p=P[w]
            for u,v in zip(p[:-1],p[1:]):
                m=max(1,int(np.hypot(*(v-u))/12))
                for t in range(m+1):
                    q=u+(v-u)*t/m;x=int((q[0]+3000)/25);y=int((q[1]+3000)/25)
                    if 0<=x<n and 0<=y<n:g[y,x]=0
        dt=cv2.distanceTransform(g,cv2.DIST_L2,5)*25;wp=shapely.prepared.prep(water.buffer(30));far=(dt>105).astype(np.uint8)
        for y in range(n):
            for x in range(n):
                if far[y,x] and (abs(x*25-2988)>2700 or abs(y*25-2988)>2700 or wp.contains(Point(x*25-2988,y*25-2988))):far[y,x]=0
        k,lb=cv2.connectedComponents(far);cells=[box(x*25-3000,y*25-3000,x*25-2975,y*25-2975) for c in range(1,k) if (lb==c).sum()*625>160000 for y,x in zip(*np.where(lb==c))];gap=unary_union(cells).buffer(80) if cells else Polygon()
        if gap.is_empty:return P,W
        pr=shapely.prepared.prep(gap);n0=len(P);keep=[k for k,(a,b) in enumerate(ed) if pr.contains(Point(nd[a])) and pr.contains(Point(nd[b]))];ids=sorted({int(v) for k in keep for v in ed[k]});re={v:n0+j for j,v in enumerate(ids)};ends={};
        for w in W:
            for v in w:ends[v]=1
        ev=np.array(list(ends));T=shapely.STRtree([Point(p) for p in P[ev]]);N=np.round(nd[ids]*4)/4;deg={}
        for k in keep:
            for v in ed[k]:deg[int(v)]=deg.get(int(v),0)+1
        P2=np.concatenate([P,N]);W2=[[re[int(ed[k][0])],re[int(ed[k][1])]] for k in keep]
        for v in ids:
            if deg[v]==1:
                p=Point(P2[re[v]]);j=T.nearest(p)
                if p.distance(Point(P[ev[j]]))<130:W2.append([re[v],int(ev[j])])
        o_=len(W);f.n=o_;f.c=[KC[int(ec[k])] for k in keep]+[7]*(len(W2)-len(keep));f.keys=1;f.w2=W2
        print('  sketch kept in',round(gap.area/1e6,2),'km2,',len(W2),'pieces');return P2,W+W2
    return f
if __name__=='__main__':
    ids=[int(x) for x in sys.argv[1:]] or [1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17]
    import pickle,os
    WT=pickle.load(open('/tmp/streets/water7.pkl','rb')) if os.path.exists('/tmp/streets/water7.pkl') else {}
    sys.path.insert(0,'/home/claude/work/v7/tools');import streets as ST
    for i in ids:
        o=old(i);h,water,parks,nd,ed,ec=o;w2=WT.get(f'm{i}',(Polygon(),0))[0];print(i,h['n'],'water: sketch',round(water.area/1e6,2),'real',round(w2.area/1e6,2),flush=True)
        water=unary_union([water]+[q for q in polys(w2.difference(box(-2650,-2650,2650,2650))) if q.area>90000 and w2.area>6e5]).buffer(0)
        S=ST.S[h['n']];c=build(i,f'/tmp/streets/c/{i}.bin',h,water,parks,h['names'],hole(o) if i in(1,3) else None,rough=(64,7000,16))
        lost=[x for x in h['names'] if x[0] not in {l[0] for l in c['lab']}] if i in(1,3) else []
        ang,bl,bw,irr,hc,ho,roof=S['pat'];H=dict(names=c['lab']+lost,parks=h['parks'],marks=h['marks'],shops=h['shops'],roof=roof,g=[hc,ho,irr]);s=pack(f'r{i}',c,H);print('  ',len(s)//1024,'KB',flush=True)
        np.save(f'/tmp/streets/c/{i}.npy',np.array([len(c['W'])]));import pickle;pickle.dump(c,open(f'/tmp/streets/c/{i}.pkl','wb'))
