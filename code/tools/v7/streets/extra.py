# many more cities: the middle of each one, 4 by 4 kilometers, every real street. names, countries and time zones come from GeoNames
import sys,json,pickle,time,os,re,unicodedata
sys.path.insert(0,'/home/claude/work/v7/tools/streets')
import real
from real import *
S=json.load(open('/tmp/streets/sel.json'));WT=pickle.load(open('/tmp/streets/water7.pkl','rb'));OUT='/tmp/streets/packed/';os.makedirs(OUT,exist_ok=True)
EU=set('AL AD AT BY BE BA BG HR CZ DK EE FI FR DE GI HU IS IE IT LV LI LT LU MT MD MC ME NL MK NO PL PT RO SM RS SK SI ES SE CH UA GB VA XK'.split());TILE=set('ES IT PT HR AL BA ME MK MT SM SI RS BG GR'.split())
def prof(g):
    c=g['c'];p=g['p']
    if c in('US','CA','AU','NZ'):return('low' if p<450000 else 'tower',[42 if p>900000 else 26,7,.1]) if p>=450000 else('low',[15,6.5,.1])
    if c in TILE:return'tile',[19,13,.7]
    if c=='FR':return'zinc' if p>300000 else 'tile',[18,11,.7]
    if c in('GB','IE'):return'pitch',[17,8.5,.8]
    if c in('RU','BY','UA','KZ','MD'):return'flat',[26,17,.4]
    if c in EU:return'pitch',[18,12,.6]
    if c in('JP','KR','TW','HK','SG','CN','MO','AE','QA','KW','BH'):return'tower',[34 if p>1500000 else 22,10,.4]
    if c in('TH','MY','PH','VN','ID','KH'):return'flat',[20 if p>1500000 else 14,8,.6]
    if c in('IL','LB','CY','GR','TR','JO','PS'):return'flat',[20,13,.5]
    return'flat',[19 if p>1500000 else 13,8 if p>500000 else 7,.6]
def pack2(c,h,q=2,tol=1.3):
    # small: half meters, streets sorted by place, every number split into a high and a low byte
    P=c['P'];use={}
    for w in c['W']:
        for k,v in enumerate(w):use[v]=use.get(v,0)+(1 if k in(0,len(w)-1) else 1)
    W=[];
    for w,cl,fl in zip(c['W'],c['wc'],c['wf']):
        out=[w[0]];cut=[k for k in range(len(w)) if k in(0,len(w)-1) or use[w[k]]>1]
        for a,b in zip(cut[:-1],cut[1:]):
            if b-a>1:
                l=LineString(P[w[a:b+1]]).simplify(tol);sx={tuple(z) for z in l.coords};out+=[w[k] for k in range(a+1,b) if tuple(P[w[k]]) in sx]
            out.append(w[b])
        p=np.round(P[out]*q).astype(int);k=np.concatenate([[True],np.any(np.diff(p,axis=0)!=0,axis=1)]);p=p[k]
        if len(p)<2:continue
        while len(p)>250:W.append((p[:250],cl,fl));p=p[249:]
        W.append((p,cl,fl))
    def mor(x,y):
        x=int(x+8192)>>6;y=int(y+8192)>>6;r=0
        for b in range(9):r|=((x>>b)&1)<<(2*b)|((y>>b)&1)<<(2*b+1)
        return r
    W.sort(key=lambda w:(mor(*w[0][0]),w[1]))
    st=np.array([w[0][0] for w in W]);ds=np.diff(st,axis=0,prepend=0);dd=np.concatenate([np.diff(w[0],axis=0) for w in W])
    pl=lambda a:np.concatenate([(a.astype(np.int16).view(np.uint16)&255).astype('u1'),(a.astype(np.int16).view(np.uint16)>>8).astype('u1')])
    R=[(k,np.round(np.array(r)*q).astype(int)) for k,r in c['R']];rs=np.array([r[0] for _,r in R]) if R else np.zeros((0,2),int);rd=np.concatenate([np.diff(r,axis=0) for _,r in R]) if R else np.zeros((0,2),int)
    A=[('wc',np.array([w[1] for w in W],'u1')),('wf',np.array([w[2] for w in W],'u1')),('wl',np.array([len(w[0]) for w in W],'u1')),('sx',pl(ds[:,0])),('sy',pl(ds[:,1])),('dx',pl(dd[:,0])),('dy',pl(dd[:,1])),('rk',np.array([k for k,_ in R],'u1')),('rl',pl(np.array([len(r) for _,r in R],int))),('rx',pl(rs[:,0])),('ry',pl(rs[:,1])),('ex',pl(rd[:,0])),('ey',pl(rd[:,1]))]
    hd={'a':[[k,len(a)] for k,a in A],'h':h,'q':q};hj=json.dumps(hd,separators=(',',':')).encode();hj+=b' '*((4-(len(hj)+4)%4)%4);b=struct.pack('<I',len(hj))+hj+b''.join(a.tobytes() for _,a in A)
    z=zlib.compressobj(9,zlib.DEFLATED,-15,9);return base64.b64encode(z.compress(b)+z.flush()).decode()
import subprocess
BIG=set('Florence,Edinburgh,Zürich,Lyon,Nice,Kyoto,Granada,Dublin,Lisbon,Oslo,Tallinn,Riga,Reykjavík,Porto,Málaga,Palma,Zagreb,Vilnius'.split(','))
def one(k):
    o=OUT+f'{k}.txt'
    if os.path.exists(o):return os.path.getsize(o)
    g=S[k];w=2000 if g['p']>640000 or g['c']=='IL' or g['n'] in BIG else 1600;f='/tmp/streets/'+g['f']
    if w<2000:
        f=f'/tmp/streets/cut_{k}.bin';subprocess.run(['/tmp/streets/cut','/tmp/streets/d/'+g['f'].split('_')[1][:-4]+'.pbf',str(g['la']),str(g['lo']),str(w),f],stdout=subprocess.DEVNULL)
    c=build(k,f,{},WT.get(f'x{k}',(Polygon(),0))[0].intersection(box(-w-80,-w-80,w+80,w+80)),Polygon(),[],None,w,False,True,False,(120,52000,44));g['w']=w
    if w<2000:os.remove(f)
    rf,gg=prof(g);s=pack2(c,dict(roof=rf,g=gg));open(o,'w').write(s);return len(s)
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]);st=int(sys.argv[3]) if len(sys.argv)>3 else 1;t=time.time();T=0;n=0
    for k in range(a,min(b,len(S)),st):
        try:T+=one(k);n+=1
        except Exception as x:print('ERR',k,S[k]['n'],repr(x)[:200],flush=True)
        if n and n%25==0:print(n,'of',len(range(a,min(b,len(S)),st)),round(T/n/1024),'KB each',round((time.time()-t)/n,1),'s each',flush=True)
    print('END',n,round(T/1e6,1),'MB',round((time.time()-t)/max(1,n),1),'s each')
