# futuristic outfits: the same recipe drives the still pictures here and the live 3D shader in the app
import numpy as np, json, sys
FIN={'matte':(0,.8,0),'satin':(.3,.4,0),'gloss':(0,.14,0),'chrome':(1,.13,0),'holo':(.85,.2,1),'mesh':(0,.62,0)}
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def H(i,j):
    p=np.modf(np.abs(i*123.34)+.137)[0];q=np.modf(np.abs(j*456.21)+.731)[0];d=p*(p+45.32)+q*(q+45.32);return np.modf(np.abs((p+d)*(q+d)))[0]
def N(x,y):
    i,j=np.floor(x),np.floor(y);f,g=x-i,y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);m=lambda a,b,t:a+(b-a)*t
    return m(m(H(i,j),H(i+1,j),f),m(H(i,j+1),H(i+1,j+1),f),g)
F=.0011
bar=lambda d,w:sm(w+F,w-F if w>F else 0,np.abs(d)) if False else np.clip((w+F-np.abs(d))/(2*F),0,1)
cell=lambda v,c:(v/c-np.floor(v/c)-.5)*c
def cloth(g,M,rg,T=.4,top=False):
    s,ca,sa=M[...,6],M[...,7],M[...,8];a=np.arctan2(sa,ca)/6.2832;leg,arm=rg==2,rg==1;tor=~leg&~arm
    if top:s=np.where(leg,-s*1.6-.02,s);tor=tor|leg;leg=leg&False
    Rr=np.where(leg,.078,np.where(arm,.05,.15));Ln=np.where(leg,.88,np.where(arm,.56,.52));x=a*6.2832*Rr;y=s*Ln;up=np.where(tor,s,1-s);z=np.zeros_like(s);side=M[...,0]
    p=g.get('p','flat');b=z
    wave=.15*(N(x*15+3,z+5)-.5)+.022*np.sin(x*62+3*N(x*9,z+1));yb=np.where(tor,.27,np.where(arm,.25,.36))+wave
    if p=='fade':b=sm(.0,1.,1-up)
    if p=='panel':b=np.where(leg,np.abs(x)<.03,np.where(arm,np.abs(x)<.022,np.abs(np.abs(a)-.25)<.075))*1.
    if p=='yoke':b=np.where(leg,s>.56,np.where(arm,s<.26,s>.72))*1.
    if p=='split':b=(side>0)*1.
    if p=='camo':b=(N(np.floor(x/.0125)*.47+7,np.floor(y/.0125)*.47+3)>.5)*1.
    if p=='melt':b=np.where(tor,(y<yb) if top else False,y>yb)*1.
    A,B=lin(hx(g['c'][0])),lin(hx(g['c'][-1]));col=A+(B-A)*b[...,None]
    fa,fb=np.array(FIN[g['f']]),np.array(FIN[g.get('f2',g['f'])]);mat=fa+(fb-fa)*b[...,None]
    l=g.get('l','none');g0,g1=z,z
    def ring(P,w):
        d=np.full_like(y,9.)
        for q in P:d=np.minimum(d,np.abs(y-q))
        return bar(d,w)
    if l=='seam':
        g0=np.where(tor,bar(np.abs(x)-.088,.0032)*(y>.03)*(y<.47),bar(np.abs(x)-.011,.0026)*(x>0)*(s>.04));g1=np.where(tor,bar(np.abs(x)-.102,.0014)*(y>.03)*(y<.47),bar(np.abs(x)-.011,.0026)*(x<=0)*(s>.04))
    if l=='ring':g0=np.where(tor,ring((.10,.385),.004),np.where(arm,ring((.13,.40),.0036),ring((.36,.64),.004)));g1=np.where(tor,ring((.125,),.0018),np.where(arm,ring((.15,),.0016),ring((.385,),.0018)))
    if l=='chev':
        q=np.where(tor,y+np.abs(x)*.75,-y+np.abs(x)*.9);c=np.where(tor,.075,.062);k=np.where(tor,(np.abs(x)<.13)*(y>.07)*(y<.43),(np.abs(x)<.055)*(s>.08)*(s<.93));n=np.floor(q/c);v=bar(cell(q,c),.0045)*k;h=(n%2);g0=v*(h<1);g1=v*(h>=1)*.8
    if l=='circuit':
        c=.021;i=np.floor(x/c);X=cell(x,c);r=H(i,z+3);h=.085+.06*r;t=y/h+r*5;j=np.floor(t);Y=(t-j-.5)*h;on=H(i,j)<.44;nx=H(i+1,j)<.44;vl=bar(X,.0015)*on*(np.abs(Y)<h*.5-.007);nd=np.hypot(X,np.abs(Y)-(h*.5-.008));g1=np.where(on,bar(nd-.0045,.0013)+bar(nd,.0014),0)*(H(i,j+9)<.6);hz=on&~nx&(H(i+4,j)<.5);g0=np.clip(vl+np.where(hz,bar(Y,.0013)*(X>0),0)+np.where((H(i-1,j)<.44)&~on&(H(i+3,j)<.5),bar((lambda q:(q-np.floor(q)-.5)*(.085+.06*H(i-1,z+3)))(y/(.085+.06*H(i-1,z+3))+H(i-1,z+3)*5),.0013)*(X<0),0),0,1)
    if l=='fibre':
        c=.0105;i=np.floor(x/c);r=H(i,z+1);on=((y*2.1-T*(.3+r)+r*7)%1.)<.3+.35*r;v=bar(cell(x,c),.0011)*on;g0=v*(r<.6);g1=v*(r>=.6)
    if l=='hex':
        c=.03;u,w=x/c,y/c;q1=np.stack([np.mod(u,1.)-.5,np.mod(w,1.732)-.866],-1);q2=np.stack([np.mod(u+.5,1.)-.5,np.mod(w+.866,1.732)-.866],-1);k=(q1**2).sum(-1)<(q2**2).sum(-1);q=np.abs(np.where(k[...,None],q1,q2));e=np.maximum(q[...,0],q[...,0]*.5+q[...,1]*.866);v=bar((.5-e)*c,.0014);lit=sm(.38,.72,N(x*9+4,y*9+T));g0=v*lit;g1=v*.10
    if l=='spine':
        fr=np.abs(a)<.25;g0=np.where(tor,bar(x,.0036)*fr*(y<.47)+bar(np.abs(np.abs(a)-.5)*.94,.003)*(~fr),np.where(arm,ring((.505,),.0034),bar(x,.0026)));g1=np.where(tor,ring((.035,),.0026)+bar(np.abs(x)-.012,.0010)*fr,np.where(arm,ring((.485,),.0012),ring((.80,),.003)))
    if l=='grid':g0=bar(cell(x,.045),.0013);g1=bar(cell(y,.045),.0013)
    if l=='melt':d=np.abs(y-yb)+(0 if top else tor*9.);g0=bar(d,.0034);g1=sm(.05,0,d)*.10*np.where(tor,y<yb,y>yb)
    pure=(M[...,9]>.94);pu=.7+.3*np.sin(6.2832*(y*1.3-T*.5));G0,G1=(lin(hx(g['g'][0])),lin(hx(g['g'][-1]))) if 'g' in g else (0,0)
    e=(np.clip(g0,0,1)[...,None]*G0+np.clip(g1,0,1)[...,None]*G1)*(pu*pure)[...,None]*g.get('k',1.) if 'g' in g else np.zeros(s.shape+(3,))
    if g['f']=='mesh' or g.get('f2')=='mesh':
        q=np.maximum(bar(cell(x,.007),.0007),bar(cell(y,.007),.0007));col=col*(1+.5*q[...,None]*(1 if g['f']=='mesh' else b[...,None]))
    return col.astype(np.float32),mat.astype(np.float32),e.astype(np.float32)
def shade(d,L):
    M=d['M'].astype(np.float32);rg=d['rg'];r,g=d['top'].astype(np.float32)/255,d['bot'].astype(np.float32)/255;shoe=np.minimum(r,g);r,g=r-shoe,g-shoe
    det=d['det'].astype(np.float32)/255*1.75;col=lin(d['col'].astype(np.float32)/255);lum=(d['col'].astype(np.float32)/255)@np.array([.3,.59,.11],np.float32);mat=np.zeros(col.shape,np.float32);mat[...,1]=.62;e=np.zeros_like(mat)
    for m,k in((r,'top'),(g,'bot')):
        if k in L:
            c,q,em=cloth(L[k],M,np.where(rg==255,0,rg),top=k=='top');mm=m[...,None];met=q[...,:1];dd=det[...,None];dd=1+(dd-1)*np.where(met>.6,.35,.85);col=col*(1-mm)+c*dd*mm;q=q.copy();q[...,1]*=np.clip(1.25-.25*det,.7,1.3);mat=mat*(1-mm)+q*mm;e=e*(1-mm)+em*mm
    sc,sg=L.get('shoe',('#121218','#ffffff'));f=cvb(lum);sh=np.clip(.35+1.0*(lum-f)*3+.65,.3,1.8);mm=shoe[...,None];col=col*(1-mm)+lin(hx(sc))*sh[...,None]*mm;mat=mat*(1-mm)+np.array([.1,.3,0],np.float32)*mm;z=M[...,2];sole=np.clip((z-.004)/.004,0,1)*np.clip((.026-z)/.004,0,1)*shoe;e+=lin(hx(sg))*sole[...,None]*.55
    return col,mat,e
def cvb(a):
    import cv2;return cv2.GaussianBlur(a,(0,0),25)
Q=lambda f,c,l='none',g=None,p='flat',f2=None,k=1.:{x:y for x,y in dict(f=f,c=c,l=l,g=g,p=p,f2=f2,k=k).items() if y is not None}
CAST=[
 dict(top=Q('holo',['#ff9ad5','#a58bff'],'seam',['#ff2e88','#c8ff2e'],'fade'),bot=Q('gloss',['#0b0a12'],'seam',['#7b4dff','#ff2e88']),shoe=['#0d0c14','#ff2e88']),
 dict(top=Q('satin',['#1b2b44','#0b1020'],'circuit',['#00d9ff','#ff7a00'],'yoke','chrome'),bot=Q('mesh',['#0c0e16'],'ring',['#00d9ff','#ff7a00']),shoe=['#e8edf5','#00d9ff'],visor='#00d9ff'),
 dict(top=Q('gloss',['#0a0d0c'],'chev',['#39ff88','#b04dff']),bot=Q('chrome',['#c7b6ff'],'none'),shoe=['#f2f2f7','#39ff88']),
 dict(top=Q('chrome',['#ff3b46','#e9eefc'],'spine',['#ffffff','#2e7bff'],'split'),bot=Q('gloss',['#0c0f1c'],'seam',['#2e7bff','#ff3b3b']),shoe=['#eef1f8','#2e7bff']),
 dict(top=Q('chrome',['#ffcd6e']),bot=Q('gloss',['#0c0910'],'seam',['#ffb300','#ff2bd6']),shoe=['#0c0910','#ffb300']),
 dict(top=Q('matte',['#15181a'],'fibre',['#c8ff2e','#00c2a8'],k=1.2),bot=Q('mesh',['#0d0f10','#1d2226'],'none',p='yoke'),shoe=['#101314','#c8ff2e'],visor='#c8ff2e'),
 dict(top=Q('chrome',['#ffb27a','#120a0c'],'melt',['#ff7a00','#ff2e63'],'melt','gloss'),bot=Q('gloss',['#120a0c'],'ring',['#ff2e63','#ff7a00']),shoe=['#120a0c','#ff7a00']),
 dict(top=Q('holo',['#b07bff','#48e0ff'],'none',p='fade'),bot=Q('mesh',['#0c0b14'],'seam',['#00e5ff','#ff2bd6']),shoe=['#f0f2fa','#b04dff']),
 dict(top=Q('gloss',['#06201f','#0a0d12'],'hex',['#2effd5','#ff4d2e'],'fade'),bot=Q('chrome',['#b9c6d8']),shoe=['#0b1012','#2effd5']),
 dict(top=Q('satin',['#ffd21f','#17131f'],'ring',['#ffffff','#ff2e88'],'camo'),bot=Q('mesh',['#17131f'],'ring',['#ffd21f','#ff2e88']),shoe=['#17131f','#ffd21f'],visor='#ffd21f'),
 dict(top=Q('chrome',['#7fa0ff','#0b0f1f'],'seam',['#ffb300','#4d7bff'],'panel','gloss'),bot=Q('satin',['#e6ebff'],'spine',['#4d7bff','#ffb300']),shoe=['#0b0f1f','#4d7bff']),
 dict(top=Q('mesh',['#0d0b0e'],'spine',['#ff2e2e','#ffffff'],k=1.2),bot=Q('gloss',['#0d0b0e'],'circuit',['#ff2e2e','#39ff88']),shoe=['#0d0b0e','#ff2e2e'],visor='#ff2e2e')]
CAST.append(dict(top=Q('satin',['#141b38','#0a0d1c'],'circuit',['#00e5ff','#ff2e88'],'yoke','gloss',1.1),bot=Q('gloss',['#0a0b14'],'seam',['#00e5ff','#ff2e88']),shoe=['#f0f3fa','#00e5ff']))
SV='#e8edf7'
THEME={4:dict(top=Q('chrome',[SV,'#08080d'],'melt',['#ff2bd6','#00e5ff'],'melt','gloss'),bot=Q('chrome',[SV]),shoe=['#e8edf7','#ff2bd6']),
 7:dict(top=Q('chrome',[SV]),bot=Q('chrome',['#08080d',SV],'melt',['#00e5ff','#7b4dff'],'melt','chrome'),shoe=['#0b0b10','#00e5ff'],visor='#e8edf7'),
 2:dict(top=Q('chrome',['#cfd8ff','#0a0a10'],'seam',['#c8ff2e','#00e5ff'],'split','gloss'),bot=Q('chrome',[SV]),shoe=['#e8edf7','#c8ff2e'],visor='#c8ff2e'),
 1:dict(top=Q('chrome',['#0a0b10',SV],'ring',['#ffffff','#2e7bff'],'yoke','chrome'),bot=Q('gloss',['#0a0b10'],'melt',['#2e7bff','#ffffff']),shoe=['#e8edf7','#2e7bff']),
 10:dict(top=Q('chrome',[SV,'#ff9ad5'],'spine',['#ff7ab8','#ffffff'],'fade'),bot=Q('holo',['#ffd6ec','#ffffff'],'none',p='fade'),shoe=['#e8edf7','#ff7ab8']),
 3:dict(top=Q('chrome',[SV,'#ff8a1f'],'chev',['#ff7a00','#ffd21f'],'fade'),bot=Q('chrome',['#23242c'],'seam',['#ff7a00','#ffd21f']),shoe=['#e8edf7','#ff7a00'])}
if __name__=='__main__':json.dump({'cast':CAST,'theme':THEME},open('looks.json','w'))
