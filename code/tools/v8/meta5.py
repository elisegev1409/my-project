# reads every person's own colors (skin, hair, top, bottom) and finds which part of the head is hair
from rb import *
import numpy as np,json,cv2,sys,os
from PIL import Image
sys.path.insert(0,'.');from pack5 import ID,OUT
import limb
SEX=['f','m','f','m','f','m','f','m','f','m','f','m','m','f','m','f','m','f','m','f','m']
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
META={}
for i,n in enumerate(ID):
    arm,me=load(n);o=me[0];m=o.data;MW=o.matrix_world;m.calc_loop_triangles();uv=m.uv_layers[0].data;S=512
    T=f'{R}Avatars/Adults/{n}/Textures/';im=np.asarray(Image.open(glob.glob(T+'*_head_color.tga')[0]).convert('RGB').resize((S,S),Image.LANCZOS));A=im.astype(np.float32)/255
    hi=[k for k,x in enumerate(m.materials) if 'head' in x.name][0];pm=np.full((S,S,3),np.nan,np.float32)
    co=np.array([(MW@v.co)[:] for v in m.vertices]);hv=set()
    for t in m.loop_triangles:
        if t.material_index!=hi:continue
        p=np.array([(uv[l].uv[0]*S-.5,(1-uv[l].uv[1])*S-.5) for l in t.loops],np.float32);c=co[list(t.vertices)];hv|=set(t.vertices)
        x0,y0=np.floor(p.min(0)).astype(int);x1,y1=np.ceil(p.max(0)).astype(int);x0,y0=max(0,x0),max(0,y0);x1,y1=min(S-1,x1),min(S-1,y1)
        if x1<x0 or y1<y0:continue
        d=(p[1,1]-p[2,1])*(p[0,0]-p[2,0])+(p[2,0]-p[1,0])*(p[0,1]-p[2,1])
        if abs(d)<1e-6:continue
        Y,X=np.mgrid[y0:y1+1,x0:x1+1];a=((p[1,1]-p[2,1])*(X-p[2,0])+(p[2,0]-p[1,0])*(Y-p[2,1]))/d;b=((p[2,1]-p[0,1])*(X-p[2,0])+(p[0,0]-p[2,0])*(Y-p[2,1]))/d;c2=1-a-b;k=(a>=-.02)&(b>=-.02)&(c2>=-.02)
        pm[Y[k],X[k]]=a[k][:,None]*c[0]+b[k][:,None]*c[1]+c2[k][:,None]*c[2]
    gn=[g.name for g in o.vertex_groups];dm=[gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in m.vertices];sel=lambda q:co[[j for j,x in enumerate(dm) if x in q]].mean(0)
    eye=(sel(('Bip01 REye',))+sel(('Bip01 LEye',)))/2;mo=sel(('Bip01 MUpperLip',));top=co[list(hv)][:,2].max();ok=~np.isnan(pm[...,0]);x,y,z=[np.nan_to_num(pm[...,j],nan=9) for j in range(3)]
    fr=ok&(np.abs(x)<.045)&(z>mo[2]+.012)&(z<eye[2]-.018)&(y<eye[1]+.03);ch=ok&(np.abs(x)<.06)&(np.abs(x)>.025)&(np.abs(z-(eye[2]-.032))<.016)&(y<eye[1]+.045)
    tn=np.median(A[ch if ch.sum()>50 else fr],0);neck=ok&(z<mo[2]-.09)&(y<eye[1]+.09)
    hairS=ok&(((z>top-.030))|((y>eye[1]+.135)&(z>mo[2]+.02)));lab=np.full((S,S),cv2.GC_PR_BGD,np.uint8);lum=A@[.3,.59,.11];lt=float(tn@[.3,.59,.11])
    # learn what hair looks like on this person from the top and back of the head, and what skin looks like from the face, then ask for every point
    lb=cv2.cvtColor(A,cv2.COLOR_RGB2LAB);L_=lb[...,0];st=lambda k:np.sqrt(np.maximum(0,cv2.blur(L_*L_,(k,k))-cv2.blur(L_,(k,k))**2));b1=cv2.GaussianBlur(lb,(0,0),2.5);b2=cv2.GaussianBlur(lb,(0,0),7)
    FT=np.dstack([lb,b1,b2,st(5),st(11),st(21)]).reshape(-1,12).astype(np.float32);hs=(hairS|(ok&(z>eye[2]+.055)&(y>eye[1]+.10))).reshape(-1);ss=(fr|ch|neck|(ok&(np.abs(x)<.035)&(np.abs(z-(eye[2]+.045))<.012)&(y<eye[1]+.02))).reshape(-1);bald=n in();rg=np.random.default_rng(1)
    hi_=np.flatnonzero(hs);si_=np.flatnonzero(ss);hi_=hi_[np.abs(FT[hi_,3:6]-np.median(FT[si_],0)[3:6]).sum(1)>(6 if n!='Male_Adult_16' else 3)];hi_=rg.choice(hi_,min(5000,len(hi_)),False);si_=rg.choice(si_,min(5000,len(si_)),False)
    rt=cv2.ml.RTrees_create();rt.setMaxDepth(9);rt.setTermCriteria((cv2.TERM_CRITERIA_MAX_ITER,60,0));rt.train(np.vstack([FT[hi_],FT[si_]]),cv2.ml.ROW_SAMPLE,np.r_[np.ones(len(hi_)),np.zeros(len(si_))].astype(np.float32));pr=rt.predict(FT)[1].reshape(S,S);pr=cv2.medianBlur((pr*255).clip(0,255).astype(np.uint8),9)
    ha=((pr>127)&ok).astype(np.uint8)*255;q=cv2.dilate(ha,np.ones((9,9),np.uint8));ha=np.where(~ok,q,ha).astype(np.uint8);mouthb=(~ok)|(ok&(np.abs(x)<.05)&(np.abs(z-mo[2])<.035)&(y>mo[1]+.012));ha[mouthb&(cv2.dilate(ha,np.ones((3,3)))==0)]=0;ha[ok&(np.abs(x)<.03)&(np.abs(z-mo[2])<.03)&(y>mo[1]+.012)]=0
    # small specks away
    cn,lbm,stt,_=cv2.connectedComponentsWithStats((ha>127).astype(np.uint8))
    for q_ in range(1,cn):
        if stt[q_,4]<260:ha[lbm==q_]=0
    dist=np.abs(np.log((A+.03)/(tn+.03))).sum(2);ck=33 if n=='Female_Adult_08' else 15;hc_=cv2.morphologyEx(ha,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(ck,ck)));ha=np.where(dist>(.45 if n!='Male_Adult_16' else .3),hc_,ha).astype(np.uint8);ha[(fr|ch)]=0
    if n in('Male_Adult_18','Female_Adult_06'):ha[:]=0
    if n=='Male_Adult_16':ha[ok&(z<mo[2])&(y<eye[1]+.07)]=0
    # brows and beard count as hair too when they are dark enough
    bw=ok&(np.abs(z-(eye[2]+.022))<.014)&(np.abs(x)<.06)&(y<eye[1]+.04)&(lum<lt*.62);ha[bw]=255;ey=ok&(np.abs(z-eye[2])<.012)&(np.abs(x)<.055)&(y<eye[1]+.03);ha[ey]=0
    ha=cv2.GaussianBlur(cv2.morphologyEx(ha,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),(0,0),1.1);Image.fromarray(ha).save(f'{OUT}/{i}_a.webp',quality=82,method=6)
    hc=np.median(A[ha>200],0) if (ha>200).sum()>200 else np.array([.2,.15,.12])
    bod=np.asarray(Image.open(glob.glob(T+'*_body_color.tga')[0]).convert('RGB').resize((512,512),Image.LANCZOS)).astype(np.float32)/255;d=limb.data(n);tp=cv2.resize(d['top'],(512,512));bt=cv2.resize(d['bot'],(512,512));sh=np.minimum(tp,bt)
    a=np.dstack([cv2.resize(d[k],(1024,1024),interpolation=cv2.INTER_AREA) for k in('top','bot','det')]);Image.fromarray(a).save(f'{OUT}/{i}_m.webp',quality=84,method=6)
    av=lambda q:[round(float(v),4) for v in lin(np.median(bod[q],0))] if q.sum()>100 else [.5,.5,.5]
    hl=float(lin(hc)@[.3,.59,.11]);META[i]=dict(g=SEX[i],**({'scarf':1} if n=='Female_Adult_06' else {}),m=1,o=1 if glob.glob(T+'*_opacity_color.tga') else 0,tone=[round(float(v),4) for v in lin(tn)],hl=round(max(hl,.004),4),hair=[round(float(v),4) for v in lin(hc)],top=av((tp>200)&(sh<60)),bot=av((bt>200)&(sh<60)))
    print(i,n,META[i],int((ha>128).sum()),flush=True)
open('/home/claude/work/v6/app/meta.js','w').write('// colors read from every body: skin, hair, top, bottom\nconst META='+json.dumps(META,separators=(',',':'))+';\n')
