# real Tel Aviv from OpenStreetMap (ODbL): every street, every house, the coast, the parks. source: github.com/ishusterman/TLV_QGIS_Project (Geofabrik extract)
import sys,re,json,struct,base64,zlib,math,random;sys.path.insert(0,'/home/claude/assets/osm')
from load import *
import numpy as np,cv2
from shapely.geometry import Polygon,MultiPolygon,LineString,box,Point
from shapely.ops import unary_union
from shapely.strtree import STRtree
random.seed(5);Q=4  # quarter meters
CL=['footway','path','steps','cycleway','pedestrian','service','living_street','residential','unclassified','tertiary_link','tertiary','secondary_link','secondary','primary_link','primary','trunk_link','trunk','motorway_link','motorway']
names=[''];ni={'':0}
def nm(s):
    s=(s or '').strip()
    if s not in ni:ni[s]=len(names);names.append(s)
    return ni[s]
W=[]
for d in rows('TLV_roads'):
    f=d['fclass'];f='path' if f.startswith('track') or f=='unknown' else f
    if f not in CL:continue
    g=geom(d['geom'])
    for l in (g.geoms if hasattr(g,'geoms') else [g]):
        x,y=loc(*l.coords.xy);p=[(round(a*Q),round(b*Q)) for a,b in zip(x,y)];q=[p[0]]
        for a in p[1:]:
            if a!=q[-1]:q.append(a)
        if len(q)<2:continue
        fl={'F':1,'T':2}.get(d['oneway'],0)|(4 if d['bridge']=='T' else 0)|(8 if d['tunnel']=='T' else 0);W.append([CL.index(f),fl,nm(d['name'] if f not in('footway','path','steps','cycleway') else ''),int(d['maxspeed'] or 0),q])
print('ways',len(W),'points',sum(len(w[4]) for w in W),'names',len(names))
# heights: the towers people know, and careful guesses for the rest
KN={'עזריאלי עגול':187,'עזריאלי משולש':169,'עזריאלי מרובע':154,'מרכז עזריאלי':26,'עזריאלי Town':177,'עזריאלי Town משרדים':96,'מידטאון TLV':183,'מידטאון TLV מגורים':190,'מגדל אלקטרה':165,'מגדל שלום מאיר':130,'מגדל נווה צדק':147,'מגדל מאייר ברוטשילד':155,'מגדל הבינלאומי':132,'מגדל לוינשטיין':125,'מגדל אלרוב':98,'מגדל בנק דיסקונט':105,'מגדל W':153,'מגדל W בוטיק':60,'מגדל NAM':152,'מגדל אביב בצמרת':151,'מגדל מנהטן':155,'מגדל One':152,'מגדלי תל אביב 1':112,'מגדלי תל אביב 2':112,'מגדלי תל אביב 3':108,'מגדלי תל אביב 4':108,'מגדל פלטינום':93,'מגדל מילניום':85,'מגדל התיכון':80,'מגדלי הארבעה 1':141,'מגדלי הארבעה 2':164,'גינדי שרונה 1':150,'גינדי שרונה 2':150,'גינדי שרונה 3':150,'מגדל החשמונאים':78,'מגדל כנרית 1':62,'מגדל כנרית 2':62,'מגדל מרגנית':107,'מגדל המטכ"ל':107,'מגדל המוזיאון':84,'מגדל אמות השקעות':98,'מגדל ארלוזרוב 17':126,'מגדל ישרוטל':108,'מגדל האופרה':84,'מגדל Sea One':82,'מגדל המלך דוד':76,'מגדל דיזנגוף':92,'מגדל על':78,'מגדל גן העיר':82,'מגדל רוטשילד 1':117,'מגדל המאה':82,'מגדל אקרו':147,'מגדל סקאיי':122,'מגדלי TOU':96,'מגדל אלפא':92,'מגדל תוצרת הארץ 1':108,'מגדלי ארניה – לנדמרק':155,"מגדלי דה וינצ'י":140,'מגדל פארק בבלי 1':155,'מגדל פארק בבלי 2':155,'מגדל טויוטה':78,'מגדל קרדן':74,'מגדל רסיטל':118,'מגדל רוגובין תדהר':76,'מגדל סונול':96,'מגדל נצבא':84,'מגדל ציון':64,'היכל מנורה מבטחים':32,'הבימה':25,'היכל התרבות':23,'מוזיאון תל אביב לאומנות':22,'דיזנגוף סנטר':25,'מגדל האשפוז':72,'היכל קבוצת שלמה':28,'שרונה מרקט':14,'מגדל דניאל פריש':96,'מגדל בית לסין':74,'מגדל לב העיר':72,'מגדל אפריקה ישראל':62,'מגדל ליבר':84,'מגדל אדגר ג':92,'מגדל אדגר א - מגדל גלית':80,'מגדל היובל':80,'מגדל הגימנסיה':86,"מגדל אסותא וילאג'":88,'מגדל אשדר':78,'מגדלי שקל':74,'מגדל רמז':84,'מגדל קרסו':70,'מגדל עמינדב':64,'מגדל הרכבת':70,'G Tel Aviv':84,'מגדלי תל אביב':18,'מגדל העירייה':52,'מגדל עתידים בניין 4':72,"עתידים מגדל ויז'ן בניין 8":150,'עיריית תל אביב-יפו':46,'הילטון תל אביב':54,'מלון קרלטון':52,'מגדל מרכז הרפואי אסותא 2':60,'סטודיו 54':38,'בית היכל הסיטי':52,'מגדל היכל המשפט תל אביב':86,'מגדל בארי נהרדעא':68}
B=[];small=0
def add(poly,h,t,name):
    p=poly.simplify(.3)
    if p.is_empty or p.area<14:return
    if hasattr(p,'geoms'):p=max(p.geoms,key=lambda q:q.area)
    c=list(p.exterior.coords)[:-1]
    if Polygon(c).exterior.is_ccw is False:c=c[::-1]
    q=[]
    for a in c:
        a=(round(a[0]*Q),round(a[1]*Q))
        if not q or a!=q[-1]:q.append(a)
    if q[0]==q[-1]:q.pop()
    if len(q)<3 or len(q)>120:q=q[:120]
    if len(q)>=3:B.append([h,t,name,q])
for d in rows('TLV_buildings'):
    g=geom(d['geom']);n=(d['name'] or '').strip();t=d['type'] or ''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        x,y=loc(*p.exterior.xy);P=Polygon(zip(x,y))
        if not P.is_valid:P=P.buffer(0)
        if P.is_empty:continue
        if hasattr(P,'geoms'):P=max(P.geoms,key=lambda q:q.area)
        a=P.area;cx,cy=P.centroid.x,P.centroid.y;r=random.random();south=cy<-1350 and cx<900;ty=0
        if n in KN:
            h=KN[n];ty=2 if t in('office','commercial') or h>95 and t not in('apartments','residential') else 3 if h>60 else 0
            if n=='עזריאלי שרונה':pass
        elif t in('roof','greenhouse','shelter','toilets'):h=3.2;ty=5
        elif t=='construction':h=9+r*20;ty=6
        elif t in('office','commercial') and a>500:h=(8+int(r*13))*3.7;ty=2
        elif t in('office','commercial','retail','hotel'):h=(3+int(r*5))*3.6;ty=1
        elif t in('industrial','warehouse'):h=6+r*6;ty=4
        elif t in('school','university','college','hospital','kindergarten','public','government','civic','synagogue','train_station'):h=(2+int(r*3))*3.7;ty=1
        elif t in('apartments','residential','dormitory'):
            f=(3+int(r*3)) if south else (4+int(r*4)) if a<380 else (5+int(r*6)) if a<800 else (6+int(r*9));h=f*3.15+1
        elif t in('house','detached','semidetached_house','terrace'):h=(1+int(r*2.4))*3.2+.6;ty=7
        elif a<45:h=2.7+r;ty=5
        elif a<95:h=(1+int(r*1.6))*3.1+.4;ty=7
        elif a<240:h=((1 if south else 2)+int(r*2.7))*3.1+.8
        elif a<720:h=((2 if south else 3)+int(r*2.8))*3.15+1
        elif a<2000:h=(3+int(r*3.5))*3.3+1;ty=1 if r>.6 else 0
        else:h=(2+int(r*3))*3.9+1;ty=4 if cx>1500 or cy<-1800 else 1
        if n=='עזריאלי שרונה':
            add(P,34,2,nm(n));c=P.centroid;add(Polygon([(c.x+(u[0]-c.x)*.56,c.y+(u[1]-c.y)*.50) for u in P.exterior.coords]),238,2,nm(n));continue
        add(P,h,ty,nm(n) if n else 0)
print('houses',len(B),'points',sum(len(b[3]) for b in B))
# the sea: everything west of the border of the city, which follows the coast; plus the river from the older water file
d=next(rows('TLV_border'));g=geom(d['geom']);g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g;x,y=loc(*g.exterior.xy);C=Polygon(zip(x,y)).buffer(0)
sea=box(-9000,-7000,9000,9500).difference(C);sea=max((sea.geoms if hasattr(sea,'geoms') else [sea]),key=lambda q:q.area)
# land in the east, north and south stays land
land=Polygon([(-3412,-4980),(-3412,-7000),(9000,-7000),(9000,9500),(884,9500),(884,6900)]+[(3000,6900),(3000,-4300),(-400,-4500),(-3300,-4950)]);sea=box(-9000,-7000,3000,9500).difference(C)
S=[]
for q in (sea.geoms if hasattr(sea,'geoms') else [sea]):
    if q.bounds[0]<-3500:S.append(q)
s5=open('/home/claude/work/v6/app/people/c0.js').read();b=base64.b64decode(re.search(r"='([^']+)'",s5).group(1));u=zlib.decompress(b,-15);n0=struct.unpack('<I',u[:4])[0];h5=json.loads(u[4:4+n0]);o=4+n0
def take(dt,c):
    global o
    a=np.frombuffer(u,dt,c,o);o+=a.nbytes;o+=(4-o%4)%4;return a
pt=take('<i2',h5['np']*2).reshape(-1,2)/10;rg=take('<u2',h5['nr']*2).reshape(-1,2)
def polys(a,b):
    p0=int(rg[:a,0].sum());R=[];r=a
    while r<b:
        rs=[]
        while True:
            c=int(rg[r,0]);rs.append([tuple(v) for v in pt[p0:p0+c]]);p0+=c;more=rg[r,1];r+=1
            if not(r<b and rg[r-1,1]):break
        R.append(Polygon(rs[0],rs[1:]))
    return R
wat=[p.buffer(0) for p in polys(*h5['g']['w'])];par=[p.buffer(0) for p in polys(*h5['g']['p'])];print('old water',[ (round(p.area),[round(v) for v in p.bounds]) for p in wat],'parks',[round(p.area) for p in par])
main=max(S,key=lambda q:q.area) if S else None;river=[w for w in wat]
# the part of the sea box that is really sea: west of the coast between south end and north end
cut=Polygon([(-9000,-7000),(-3450,-7000),(-3430,-4980)]+[(-3412,-4900),(-600,6900),(884,6900),(900,9500),(-9000,9500)]).buffer(0)
sx,sy=np.array(C.exterior.xy[0]),np.array(C.exterior.xy[1]);ws=main.intersection(box(-9000,-7000,1200,9500)) if main else None
W2=unary_union([ws.intersection(Polygon([(-9000,-7000),(-3440,-7000),(-3420,-5000),(-3200,-4200),(-2700,-2600),(-1600,-1200),(-1000,900),(-650,2100),(100,3300),(500,4600),(900,6900),(900,9500),(-9000,9500)]).buffer(420))]+river) if ws else unary_union(river)
W2=W2.intersection(box(-8000,-6400,9000,8500));sea=[p for p in (W2.geoms if hasattr(W2,'geoms') else [W2]) if p.area>900];print('water',len(sea),[round(p.area) for p in sea][:6])
# parks: open ground with paths and without houses
G=12;X0,Y0,NX,NY=-3500,-5000,int(10600/G),int(13000/G);img=np.zeros((NY,NX),np.uint8);pa=np.zeros_like(img);rd=np.zeros_like(img);lm=np.zeros_like(img);px=lambda P,k=1/Q:np.array([[(a*k-X0)/G,(b*k-Y0)/G] for a,b in P],np.float32)
cv2.fillPoly(lm,[px(C.exterior.coords,1).astype(np.int32)],1)
for p in sea:cv2.fillPoly(lm,[px(p.exterior.coords,1).astype(np.int32)],0)
for b in B:cv2.fillPoly(img,[px(b[3]).astype(np.int32)],1)
for w in W:
    if w[0]<=3:cv2.polylines(pa,[px(w[4]).astype(np.int32)],False,1,1)
    elif w[0]>=5:cv2.polylines(rd,[px(w[4]).astype(np.int32)],False,1,2 if w[0]>=10 else 1)
db=cv2.distanceTransform(1-img,cv2.DIST_L2,5)*G;dp=cv2.distanceTransform(1-pa,cv2.DIST_L2,5)*G;dr=cv2.distanceTransform(1-rd,cv2.DIST_L2,5)*G
gr=((lm>0)&(db>26)&(dr>14)&(dp<70)).astype(np.uint8);gr=cv2.morphologyEx(gr,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));gr=cv2.morphologyEx(gr,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));cs,hi=cv2.findContours(gr,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);PK=list(par)
for c in cs:
    if len(c)>=4 and cv2.contourArea(c)*G*G>5000:
        q=Polygon([(X0+(a[0][0]+.5)*G,Y0+(a[0][1]+.5)*G) for a in c]).buffer(0)
        if not q.is_empty:PK+=[r.simplify(4) for r in (q.geoms if hasattr(q,'geoms') else [q])]
PK=unary_union(PK).difference(unary_union(sea));PK=[p for p in (PK.geoms if hasattr(PK,'geoms') else [PK]) if p.area>1500];print('parks',len(PK),round(sum(p.area for p in PK)/1e6,2),'km2')
# trees in the parks
TR=[]
bt=STRtree([LineString([(a/Q,b/Q) for a,b in w[4]]) for w in W if w[0]>=4])
for p in PK:
    n=int(p.area/230);x0,y0,x1,y1=p.bounds;k=0
    for _ in range(n*4):
        if k>=n:break
        a,b=random.uniform(x0,x1),random.uniform(y0,y1)
        if p.contains(Point(a,b)) and (math.sin(a*.021)+math.sin(b*.017+a*.009)>-.4):TR.append((a,b));k+=1
print('park trees',len(TR))
def ring(P):
    c=list(P.exterior.coords)[:-1];return [(round(a*2),round(b*2)) for a,b in c]
R=[[0,ring(p.simplify(1.2))] for p in sea]+[[1,ring(p.simplify(1.5))] for p in PK]
def dl(L):
    a=[]
    for q in L:
        l=(0,0)
        for p in q:a+=[p[0]-l[0],p[1]-l[1]];l=p
    return np.array(a,'<i2')
arrs=[('wc',np.array([w[0] for w in W],'u1')),('wf',np.array([w[1] for w in W],'u1')),('ws',np.array([min(255,w[3]) for w in W],'u1')),('wn',np.array([w[2] for w in W],'<u2')),('wl',np.array([len(w[4]) for w in W],'<u2')),('wp',dl([w[4] for w in W])),('bh',np.array([round(b[0]*10) for b in B],'<u2')),('bt',np.array([b[1] for b in B],'u1')),('bn',np.array([b[2] for b in B],'<u2')),('bl',np.array([len(b[3]) for b in B],'u1')),('bp',dl([b[3] for b in B])),('rk',np.array([r[0] for r in R],'u1')),('rl',np.array([len(r[1]) for r in R],'<u2')),('rp',dl([r[1] for r in R])),('tp',np.array([round(v*2) for t in TR for v in t],'<i2'))]
print({k:len(a) for k,a in arrs})
head={'n':names,'cl':CL,'a':[[k,a.dtype.str,len(a)] for k,a in arrs]};hj=json.dumps(head,ensure_ascii=False,separators=(',',':')).encode();hj+=b' '*((4-(len(hj)+4)%4)%4);blob=struct.pack('<I',len(hj))+hj
for k,a in arrs:
    blob+=a.tobytes();blob+=b'\0'*((4-len(blob)%4)%4)
z=zlib.compressobj(9,zlib.DEFLATED,-15);d=z.compress(blob)+z.flush();open('/home/claude/work/v6/app/people/r0.js','w').write("// Tel Aviv, streets and houses: © OpenStreetMap contributors, ODbL\nPACK['r0']='"+base64.b64encode(d).decode()+"'");print('file',round(len(d)*4/3/1024),'KB, raw',len(blob)//1024)

v=6;I=np.full((14000//v,10600//v,3),(214,222,226),np.uint8);f=lambda P,k:np.array([[(a*k+3600)/v,(8000-b*k)/v] for a,b in P],np.int32)
for t,q in R:cv2.fillPoly(I,[f(q,.5)],(214,150,60) if t==0 else (96,190,120))
for w in sorted(W,key=lambda w:w[0]):cv2.polylines(I,[f(w[4],1/Q)],False,(255,255,255) if w[0]<10 else (90,190,255) if w[0]<17 else (60,110,250),1 if w[0]<10 else 2)
for b in B:cv2.fillPoly(I,[f(b[3],1/Q)],(max(0,170-b[0]),max(0,150-b[0]),150) if b[0]<150 else (0,0,160))
cv2.imwrite('/home/claude/work/v6/s/tlv.png',I)
