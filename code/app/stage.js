// the live 3D stage: one drawing surface for the whole app, only a few people in memory, and real light from the place they stand in
window.PACK={};
const STAGE=(()=>{
const T=window.V3,V=(x,y,z)=>new T.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,sm=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t)},still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const FAB={matte:[.86,.25],denim:[.8,.35],knit:[.95,.7],satin:[.42,.5],gloss:[.24,.2],leather:[.38,.1]};
const NOISE=`float H2(vec2 p){float a=fract(abs(p.x*123.34)+.137),b=fract(abs(p.y*456.21)+.731),d=a*(a+45.32)+b*(b+45.32);return fract(abs((a+d)*(b+d)));}
float N2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(H2(i),H2(i+vec2(1,0)),f.x),mix(H2(i+vec2(0,1)),H2(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){return N2(p)*.5+N2(p*2.03+7.)*.27+N2(p*4.1+3.)*.15+N2(p*8.3)*.08;}
`;
// light of a place: soft light from every side (SH), reflections (a small round picture), one main light with a shadow
const LIGHT=`uniform vec3 uSH[9];uniform sampler2D uEnv;uniform vec3 uL,uLC;uniform float uExp;
vec3 irr(vec3 n){return max(vec3(0.),uSH[0]+uSH[1]*n.y+uSH[2]*n.z+uSH[3]*n.x+uSH[4]*(n.x*n.y)+uSH[5]*(n.y*n.z)+uSH[6]*(3.*n.z*n.z-1.)+uSH[7]*(n.x*n.z)+uSH[8]*(n.x*n.x-n.y*n.y));}
vec3 env(vec3 d,float l){vec3 c=textureLod(uEnv,vec2(atan(d.x,-d.z)*.1591549+.5,acos(clamp(d.y,-1.,1.))*.3183099),l).rgb;return c*c*8.;}
vec3 tone(vec3 c){c*=uExp;float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p>=.76){float d=.24,n=1.-d*d/(p+d-.76);c*=n/p;float g=1.-1./(.15*(p-n)+1.);c=mix(c,vec3(n),g);}return mix(12.92*c,1.055*pow(max(c,vec3(0.)),vec3(.41667))-.055,step(.0031308,c));}
`;
const SHADOW=`uniform highp sampler2DShadow uSh;uniform mat4 uSM;uniform float uShR;
float shade(vec3 w,float r){vec4 p=uSM*vec4(w,1.);vec3 q=p.xyz*.5+.5;if(q.x<0.||q.y<0.||q.x>1.||q.y>1.||q.z>1.)return 1.;float a=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832,s=0.;for(int i=0;i<TAPS;i++){float f=sqrt((float(i)+.5)/float(TAPS)),t=a+float(i)*2.39996;s+=texture(uSh,vec3(q.xy+vec2(cos(t),sin(t))*f*r*uShR,q.z-.0012));}return s/float(TAPS);}
`;
const PV=`attribute vec4 suv;attribute vec2 sfw;attribute vec3 aL;varying vec3 vB,vBN,vN,vW,vP;varying vec2 vUv,vS2;varying vec3 vL;varying vec4 vS;uniform float uGl,uT;
float h1(float n){return fract(sin(n*91.7)*4375.5);}
#include <skinning_pars_vertex>
void main(){vec3 objectNormal=normal,transformed=position;vUv=uv;vB=position;vBN=normal;vS=suv;vS2=sfw;vL=aL;
#include <skinbase_vertex>
#include <skinnormal_vertex>
#include <skinning_vertex>
if(uGl>0.){float q=floor(transformed.y*11.),r=h1(q+floor(uT*17.)*3.1);transformed.x+=(r-.5)*uGl*step(1.-uGl*.75,h1(q*1.7+floor(uT*17.)))*.9;transformed.z+=(h1(r*9.)-.5)*uGl*.25;}
vP=transformed;vec4 w=modelMatrix*vec4(transformed,1.);vW=w.xyz;vN=mat3(modelMatrix)*objectNormal;gl_Position=projectionMatrix*viewMatrix*w;}`;
const PF=`#define TAPS 9
varying vec3 vB,vBN,vN,vW,vP;varying vec2 vUv,vS2;varying vec3 vL;varying vec4 vS;
uniform sampler2D uMap,uDat,uMask,uTop,uBot,uTopP,uBotP,uFr,uBk,uFace;uniform float uGl,uT,uHeat,uDim,uCut,uHolo,uSkL,uFOn,uMir,uNS,uMan,uFin;uniform vec2 uDis,uScan;uniform vec3 uDisC,uSk,uShoe,uTone,uHairC,uC1,uC2,uEyeC,uAvT,uAvB;uniform vec4 uRim,uLen,uTB,uBB,uRo,uCl;uniform mat3 uFM;uniform vec3 uFG;uniform vec2 uTS;uniform float uFade;
`+NOISE+LIGHT+SHADOW+`
vec3 gE=vec3(0.);
void body(){if(uCut>-50.){float v=vP.z-uCut;if(v<0.)discard;gE+=uDisC*smoothstep(.07,0.,v)*5.;}if(uDis.y>.5){float n=N2(vP.xy*24.)*.6+N2(vP.zy*62.)*.4,v=vP.y+n*.22-uDis.x;if(v>0.)discard;gE+=uDisC*(smoothstep(-.17,0.,v)*1.6+smoothstep(-.03,0.,v)*6.);}
if(uGl>0.){float q=floor(vP.y*26.),k=floor(uT*15.),r=H2(vec2(q,k));if(r<uGl*.42)discard;gE+=mix(vec3(1.,.05,.5),vec3(0.,.85,1.),step(.5,H2(vec2(k,q))))*step(1.-uGl*.6,r)*2.6;}
if(uHeat>0.){float n=fbm(vP.xy*7.+vec2(vP.z*3.,-uT*.25)),th=1.-uHeat*.95,q=smoothstep(th,th+.22,n);gE+=mix(vec3(1.,.10,.01),vec3(1.,.66,.26),q)*(q*3.6+smoothstep(th-.10,th+.05,n)*.5);}
gE+=uRim.rgb*uScan.y*(exp(-abs(vP.y-uScan.x)*46.)*5.+exp(-abs(vP.y-uScan.x)*9.)*.5);}
vec4 dat(vec2 u){u=clamp(u,.002,.998)*.5;return vec4(texture2D(uDat,u).r,texture2D(uDat,u+vec2(.5,0.)).r,texture2D(uDat,u+vec2(0.,.5)).r,texture2D(uDat,u+vec2(.5)).r);}
// cloth wraps around the whole body: front, sides, under the arms and between the legs all get the same fabric
vec3 wrap(sampler2D t,float s){vec3 w=pow(abs(normalize(vBN)),vec3(7.));w/=w.x+w.y+w.z;vec3 p=vB*s;return texture2D(t,vec2(vBN.z<0.?-p.x:p.x,p.y)).rgb*w.z+texture2D(t,vec2(vBN.x<0.?-p.z:p.z,p.y)+.37).rgb*w.x+texture2D(t,vec2(p.x,p.z)+.61).rgb*w.y;}
float ggx(float nh,float a){float a2=a*a,d=nh*nh*(a2-1.)+1.;return a2/(3.14159*d*d);}
float vis(float nl,float nv,float a){float k=a*.5+.001;return .25/((nl*(1.-k)+k)*(nv*(1.-k)+k));}
vec2 ab(float r,float nv){vec4 c=r*vec4(-1.,-.0275,-.572,.022)+vec4(1.,.0425,1.04,-.04);float a=min(c.x*c.x,exp2(-9.28*nv))*c.x+c.y;return vec2(-1.04,1.04)*a+c.zw;}
void main(){body();float al=1.;vec4 C=texture2D(uMap,vUv),D=dat(vUv);vec3 A=C.rgb;float sk=0.,hr=0.,ey=0.,ro=.85,sp=.03,sh=.25,ns=uNS;float ao=mix(.32,1.,smoothstep(0.,.92,D.a));
vec3 Ng=normalize(vN)*((gl_FrontFacing?1.:-1.)*(uMir>.5?-1.:1.));
#if KIND==0
 vec3 m=texture2D(uMask,vUv).rgb;float s=min(m.r,m.g),t=m.r-s,b=m.g-s,d=mix(1.,m.b*1.75,.8),lu=dot(A,vec3(.3,.59,.11));sk=1.-max(max(t,b),s);
 // jewelry, watches and belts on the skin are not skin
 sk*=smoothstep(.95,.35,length(A/(lu+.02)-uTone/(dot(uTone,vec3(.3,.59,.11))+.02))*.9+abs(log((lu+.03)/(dot(uTone,vec3(.3,.59,.11))+.03)))*.45);A*=mix(vec3(1.),uSk,sk);
 float arm=step(abs(vL.y-1.),.5),leg=step(abs(vL.y-2.),.5),ed=0.;
 if(uLen.x>=0.&&arm>.5){float w=fwidth(vL.x)+.002,c=1.-smoothstep(uLen.x-w,uLen.x+w,vL.x);float n=c*(1.-t),o=(1.-c)*t;A=mix(A,uAvT*1.,n);A=mix(A,uTone*uSk*(.94+.12*N2(vB.xy*40.)),o);t=c;sk=1.-c;ns*=mix(1.,.15,max(n,o));d=mix(d,1.,o);ed=c*smoothstep(uLen.x-.035,uLen.x-.028,vL.x);ao=mix(ao,1.,o*.6);}
 if(uLen.y>=0.&&leg>.5){float w=fwidth(vL.x)+.002,c=1.-smoothstep(uLen.y-w,uLen.y+w,vL.x);float n=c*(1.-b)*(1.-s),o=(1.-c)*b;A=mix(A,uAvB,n);A=mix(A,uTone*uSk*(.94+.12*N2(vB.xy*40.)),o);b=max(b*c,n);sk=max(sk*(1.-c),o);ns*=mix(1.,.15,max(n,o));d=mix(d,1.,o);ed=max(ed,c*smoothstep(uLen.y-.02,uLen.y-.014,vL.x));ao=mix(ao,1.,o*.6);}
 if(uCl.x>.5){vec3 f=wrap(uTop,uTS.x);vec2 p=(vB.xy-uTB.xy)/uTB.zw;if(uCl.x>1.5&&p.x>0.&&p.x<1.&&p.y>0.&&p.y<1.&&vBN.z>.05){vec4 q=texture2D(uTopP,p);f=mix(f,q.rgb,q.a*smoothstep(.05,.25,vBN.z));}A=mix(A,f*d,t);}
 if(uCl.y>.5)A=mix(A,wrap(uBot,uTS.y)*d,b);
 if(uCl.z>.5){float w=vS2.y*(1.-s)*mix(1.,t,uCl.w);vec3 F=texture2D(uFr,vS.xy).rgb,K=texture2D(uBk,vS.zw).rgb;A=mix(A,mix(K,F,smoothstep(-.14,.10,vS2.x))*.92,w);ns*=mix(1.,.55,w);}
 if(uShoe.r>=0.)A=mix(A,uShoe*clamp(.5+sqrt(lu)*1.05,.3,1.6),s);
 A*=1.-ed*.28;ro=mix(.90,.5,s);ro=mix(ro,uRo.x,t*step(.5,uCl.x));ro=mix(ro,uRo.y,b*step(.5,uCl.y));sh=mix(.22,.05,s);sh=mix(sh,uRo.z,t*step(.5,uCl.x));sh=mix(sh,uRo.w,b*step(.5,uCl.y));
 ro=mix(ro,.52,sk);ro=clamp(ro-D.b*.55*(1.-sk*.4),.12,1.);sp=mix(mix(.018,.04,s)+D.b*.07,.028,sk);sh*=1.-sk;
#elif KIND==1
 float l0=dot(A,vec3(.3,.59,.11)),tl=dot(uTone,vec3(.3,.59,.11));hr=texture2D(uMask,vUv).r;ey=smoothstep(.4,.6,vL.z);hr*=1.-ey;vec3 o=A;
 if(uHairC.r>=0.){float k=l0/max(.004,uHairC.b<-1.?1.:uSkL);A=mix(A,uHairC*clamp(k,.15,3.2),hr);}
 float sc=1.-hr;A=mix(A,A*uSk,sc*(1.-ey));
 if(uFOn>.5){vec3 q=uFM*vec3(vB.xy,1.);vec4 F=texture2D(uFace,q.xy);float w=smoothstep(.10,.45,vBN.z)*F.a*step(abs(q.x-.5),.5)*step(abs(q.y-.5),.5)*(1.-ey);A=mix(A,F.rgb*uFG,w);hr*=1.-w;}
 sk=(1.-hr)*(1.-ey);ro=mix(.50,.62,hr)-D.b*.35*sk;sp=mix(.028,.045,hr);sh=0.;
 // the iris keeps its color or gets a new one; the ball is wet and round
 if(ey>.01){ro=mix(ro,.10,ey);sp=mix(sp,.05,ey);ns*=1.-ey;ao=mix(ao,mix(.62,1.,D.a),ey);float ir=ey*smoothstep(.62,.40,l0)*smoothstep(.0,.02,l0);if(uEyeC.r>=0.)A=mix(A,uEyeC*(l0*2.6+.05),ir*step(.04,l0));A=mix(A,A*1.25+.01,ir);A=min(A,vec3(.78));}
#else
 al=C.a;if(al<CUT)discard;hr=1.;D=vec4(.5,.5,.2,1.);ao=mix(.75,1.,smoothstep(-.4,.6,Ng.y));if(uHairC.r>=0.)A=uHairC*clamp(dot(A,vec3(.3,.59,.11))/max(.004,uSkL),.15,3.2);ro=.6;sp=.045;sh=0.;
#endif
 // fine relief from the scan
 vec3 N=Ng;
#if KIND<2
 {vec2 q=(D.rg*2.-1.)*ns;vec3 dx=dFdx(vW),dy=dFdy(vW);vec2 ux=dFdx(vUv),uy=dFdy(vUv);vec3 r1=cross(dy,Ng),r2=cross(Ng,dx);vec3 Tt=r1*ux.x+r2*uy.x,Bt=r1*ux.y+r2*uy.y;float im=inversesqrt(max(max(dot(Tt,Tt),dot(Bt,Bt)),1e-20));N=normalize(Tt*im*q.x-Bt*im*q.y*-1.*uFin+Ng*sqrt(max(.05,1.-dot(q,q))));}
 {float f=max(length(dFdx(vUv)),length(dFdy(vUv)));float fade=smoothstep(.0011,.0003,f);if(fade>0.){vec2 g=vUv*mix(900.,520.,sk);float n0=N2(g),nx=N2(g+vec2(.35,0.))-n0,ny=N2(g+vec2(0.,.35))-n0;N=normalize(N+(dFdx(vW)*0.+cross(Ng,vec3(0.,1.,0.)))*nx*.35*fade*(1.-ey)+vec3(0.,1.,0.)*ny*.35*fade*(1.-ey));}}
#endif
 if(uMan>.5){vec3 A0=A;A=vec3(.86,.84,.82);sk=0.;hr=0.;ey=0.;ro=.32;sp=.05;sh=0.;N=normalize(mix(N,Ng,.75));
#if KIND==0
 if(max(max(t,b),s)>.5&&uMan<1.5){A=A0;ro=.8;sh=.3;N=Ng;}
#endif
 }
 vec3 E=normalize(cameraPosition-vW);float nl=dot(N,uL),nv=max(dot(N,E),.02);vec3 H=normalize(uL+E);float nh=max(dot(N,H),0.),vh=max(dot(E,H),0.),S=shade(vW+Ng*.014,1.);
 vec3 wr=vec3(.46,.20,.10)*sk+vec3(.35)*hr,df=clamp((vec3(nl)+wr)/(1.+wr),0.,1.);df=mix(df,df*df*.35+df*.65,sk*.6);vec3 Sc=mix(vec3(S),pow(vec3(S),vec3(.42,.8,1.)),sk);
 vec3 aoc=pow(vec3(ao),mix(vec3(1.),vec3(.50,.85,1.05),sk));
 vec3 I0=irr(mix(N,Ng,sk*.45)),L1=uLC*df*Sc+I0*aoc;
 float s1=max(0.,dot(N,normalize(vec3(-.95,.12,-.05)))),s2=max(0.,dot(N,normalize(vec3(.95,.12,-.05))));vec3 side=(uC1*s1*s1+uC2*s2*s2)*ao;L1+=side;
 float Fk=pow(1.-nv,5.);vec3 col=A*L1;
 // light that goes through ears and thin skin
 col+=A*sk*vec3(1.,.22,.08)*uLC*pow(clamp(dot(E,-uL),0.,1.),3.)*.12*(1.-ao*.5);
 // shine
 float a1=max(ro*ro,.02);vec3 spc=vec3(0.);float F0=sp,Fv=F0+(1.-F0)*pow(1.-vh,5.),nlc=max(nl,0.);
 if(hr<.99){float g=ggx(nh,a1)*vis(nlc,nv,a1);if(sk>.5){float a2=.09;g=mix(g,ggx(nh,a2)*vis(nlc,nv,a2),.28);}spc+=uLC*S*nlc*g*Fv*(1.-hr);vec3 Rf=reflect(-E,N);vec2 b2=ab(ro,nv);float so=clamp(pow(nv+ao,exp2(-16.*ro-1.))-1.+ao,0.,1.);spc+=env(Rf,ro*6.2)*(F0*b2.x+b2.y)*so*(1.-hr)*mix(1.,.8,sk);}
 if(hr>.01){vec3 dn=normalize(vec3(.12*sin(vB.y*60.+vB.x*90.),-1.,.25)),tg=normalize(dn-N*dot(dn,N)+N*(D.r-.5)*.5);float th=dot(tg,H),s0=sqrt(max(0.,1.-pow(th+.10,2.))),s3=sqrt(max(0.,1.-pow(th-.14,2.)));spc+=hr*uLC*S*smoothstep(-.3,.5,nl)*(pow(s0,120.)*.045+pow(s3,28.)*A*.55)*ao;spc+=hr*env(reflect(-E,N),4.4)*(.004+A*.10+.03*Fk)*ao;}
 // fluff on cloth
 spc+=(I0+uLC*S*max(0.,nl*.5+.5)*.35)*sh*pow(1.-nv,3.2)*ao*(A*.7+.12);
 col+=spc;col+=A*gE*.3+gE*.7;float fc=1.-nv;col+=uRim.rgb*uRim.a*pow(fc,2.4);
 col=tone(col);
 if(uDim<1.)col=mix(uRim.rgb*uRim.a*.45*pow(fc,1.6),col,uDim);
 if(uHolo>0.){float l=dot(col,vec3(.3,.59,.11)),ln=.78+.22*sin(vP.y*330.-uT*10.),fl=.92+.08*step(.12,fract(uT*3.7));vec3 h=mix(uDisC,vec3(1.),.18+l*.45+pow(fc,1.6)*.45)*(.80+l*.35)*mix(1.,ln,.5)*fl;h=mix(h,col,.18);col=mix(col,h,uHolo);al*=mix(1.,clamp(.62+.4*pow(fc,1.1)+.12*(ln-1.),0.,1.),uHolo);}
 al=min(al,1.);gl_FragColor=vec4(col*al,al)*uFade;}`;
const DV=`#include <skinning_pars_vertex>
void main(){vec3 transformed=position;
#include <skinbase_vertex>
#include <skinning_vertex>
gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(transformed,1.);}`;

// files
const got={},need=f=>got[f]??=new Promise((ok,no)=>{const e=document.createElement('script');e.src='people/'+f+'.js';e.onload=()=>{e.remove();ok()};e.onerror=()=>{delete got[f];e.remove();no(Error('file '+f))};document.head.append(e)});
const open=async f=>{await need(f);const b=atob(PACK[f]),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);const u=await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer(),n=new Uint32Array(u,0,1)[0],head=JSON.parse(new TextDecoder().decode(new Uint8Array(u,4,n)));let o=4+n;return{head,take:(K,c)=>{const r=new K(u,o,c);o+=r.byteLength;o+=(4-o%4)%4;return r}}};
// a picture goes to the graphics chip and is then thrown out of normal memory at once
const tex=async(f,o={})=>{let b,im;const bo={premultiplyAlpha:'none',colorSpaceConversion:'none',...(o.size?{resizeWidth:o.size,resizeHeight:o.size,resizeQuality:'high'}:{})};if(noFetch<2)try{const r=await fetch(f);if(!r.ok)throw 0;b=await createImageBitmap(await r.blob(),bo)}catch{b=null;noFetch++}
 if(!b){im=new Image;im.decoding='async';im.src=f;try{await im.decode()}catch{throw Error('picture '+f)}b=im;try{b=await createImageBitmap(im,bo)}catch{}}
 const t=new T.Texture(b);t.flipY=false;t.colorSpace=o.srgb?T.SRGBColorSpace:T.NoColorSpace;if(o.red)t.format=T.RedFormat;t.anisotropy=o.an??4;t.minFilter=T.LinearMipmapLinearFilter;if(o.wrap)t.wrapS=T.RepeatWrapping;t.onUpdate=()=>{t.onUpdate=null;b.close?.();if(im)im.src=''};t.needsUpdate=true;return t};
let noFetch=0;
const blank=()=>{const t=new T.DataTexture(new Uint8Array([200,200,200,255]),1,1);t.needsUpdate=true;return t};
const img=(c,o={})=>{const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=o.clamp?T.ClampToEdgeWrapping:o.mir?T.MirroredRepeatWrapping:T.RepeatWrapping;t.anisotropy=4;return t};
const moveC={},moves=g=>moveC[g]??=(async()=>{const{head,take}=await open(g),nb=head.n.length,F=Object.values(head.c).reduce((a,c)=>a+c[1],0),Q=take(Int16Array,F*nb*4),P=take(Int16Array,F*3),c={};for(const[k,[o,n,d,sp]]of Object.entries(head.c)){const t=Float32Array.from({length:n},(_,i)=>i*d/Math.max(1,n-1));c[k]={d,sp,t,p:Float32Array.from(P.subarray(o*3,(o+n)*3),v=>v/1e4),q:head.n.map((_,b)=>{const r=new Float32Array(n*4);for(let i=0;i<n;i++)for(let j=0;j<4;j++)r[i*4+j]=Q[((o+i)*nb+b)*4+j]/32767;return r})}}delete PACK[g];return{n:head.n,hip:head.hip,c}})();
const LOOP1=/^walk|^strut|^stroll/;
const lin=h=>{const c=new T.Color(h);return[c.r,c.g,c.b]};
let place=null;const G={uSH:{value:Array.from({length:9},()=>V(0,0,0))},uEnv:{value:null},uL:{value:V(.5,.7,.6).normalize()},uLC:{value:new T.Color(2,2,2)},uExp:{value:1},uSh:{value:null},uSM:{value:new T.Matrix4()},uShR:{value:.006},uC1:{value:new T.Color(0,0,0)},uC2:{value:new T.Color(0,0,0)},uMir:{value:0}};
const depthM=()=>new T.ShaderMaterial({vertexShader:DV,fragmentShader:'void main(){gl_FragColor=vec4(1.);}',side:T.DoubleSide});

const people={};let made=0;
const load=(id,copy='')=>{const key=id+copy;let p=people[key];if(!p){p=people[key]={key,id,used:performance.now(),job:null,P:null};p.job=make(id,key).then(q=>{if(people[key]!=p){q.free();throw Error('gone')}p.P=q;return q}).catch(e=>{if(people[key]==p)delete people[key];throw e})}p.used=performance.now();return p.job};
// only this many people stay in memory. everyone else is given back completely
let MAX=3;const maxP=n=>{MAX=n;trim()};const trim=()=>{const l=Object.values(people).filter(p=>p.P&&!cast.includes(p.P)&&!p.P.pin).sort((a,b)=>b.used-a.used),n=cast.length;for(const p of l.slice(Math.max(0,MAX-n))){delete people[p.key];p.P.free()}};
const make=async(id,key)=>{init();const M=META[id];made++;const[{head:h,take},mv]=await Promise.all([open(String(id)),moves(M.g)]);delete PACK[id];delete got[id];
 const[b,n,hd,hn,mk,hm,hr]=await Promise.all([tex(`people/${id}_b.webp`,{srgb:1}),tex(`people/${id}_n1.webp`,{red:1}),tex(`people/${id}_h.webp`,{srgb:1}),tex(`people/${id}_i1.webp`,{red:1}),M.m?tex(`people/${id}_m.webp`):blank(),tex(`people/${id}_a.webp`,{red:1}),M.o?tex(`people/${id}_o.webp`,{srgb:1,size:512}):null]);
 const pos=Float32Array.from(take(Int16Array,h.v*3),v=>v/15e3),n8=take(Int8Array,h.v*4),nor=new Float32Array(h.v*3),aL=new Float32Array(h.v*3);for(let i=0;i<h.v;i++){for(let j=0;j<3;j++)nor[i*3+j]=n8[i*4+j]/127;aL[i*3+2]=n8[i*4+3]/127}
 const g=new T.BufferGeometry(),at=(k,a,s,z)=>g.setAttribute(k,new T.BufferAttribute(a,s,z)),uv=take(Uint16Array,h.v*2),si=take(Uint8Array,h.v*4),sw=take(Uint8Array,h.v*4);at('position',pos.slice(),3);at('normal',nor,3);at('uv',uv,2,true);at('skinIndex',si,4);at('skinWeight',sw,4,true);at('suv',new Float32Array(h.v*4),4);at('sfw',new Float32Array(h.v*2),2);at('aL',aL,3);g.setIndex(new T.BufferAttribute(take(Uint16Array,h.i),1));
 const dn=nor.slice(),wd={};for(let i=0;i<h.v;i++){const k=Math.round(pos[i*3]*2e3)+','+Math.round(pos[i*3+1]*2e3)+','+Math.round(pos[i*3+2]*2e3);(wd[k]??=[]).push(i)}for(const k in wd){const l=wd[k];if(l.length<2)continue;let a=0,b2=0,c=0;for(const i of l){a+=nor[i*3];b2+=nor[i*3+1];c+=nor[i*3+2]}const m=Math.hypot(a,b2,c)||1;for(const i of l){dn[i*3]=a/m;dn[i*3+1]=b2/m;dn[i*3+2]=c/m}}
 const root=new T.Group(),man=new T.Group(),bones=h.b.map((q,i)=>{const o=new T.Bone();o.name='b'+i;o.position.set(q[1],q[2],q[3]);o.quaternion.set(q[4],q[5],q[6],q[7]);return o});h.b.forEach((q,i)=>q[0]>=0?bones[q[0]].add(bones[i]):man.add(bones[i]));root.add(man);man.updateMatrixWorld(true);const sk=new T.Skeleton(bones),ix=Object.fromEntries(h.n.map((x,i)=>[x,i])),RM=sk.boneInverses.map(m=>m.clone().invert()),bp=x=>new T.Vector3().setFromMatrixPosition(RM[ix[x]]),BP=x=>bp(x).toArray();
 // where every point is along an arm or a leg: 0 shoulder or hip, .5 elbow or knee, 1 wrist or ankle
 {const kd=h.n.map(x=>/UpperArm|Forearm|ForeTwist|UpArmTwist|Hand|Finger/.test(x)?1:/Thigh|Calf|Foot|Toe/.test(x)?2:0),sd=h.n.map(x=>x[0]=='L'?'L':'R'),seg={};for(const s of['L','R']){seg[s+1]=[bp(s+' UpperArm'),bp(s+' Forearm'),bp(s+' Hand')];seg[s+2]=[bp(s+' Thigh'),bp(s+' Calf'),bp(s+' Foot')]}const p=V(0,0,0),d=V(0,0,0),a=V(0,0,0);for(let i=0;i<h.v;i++){const j=si[i*4],k=kd[j];aL[i*3+1]=k;if(!k)continue;const[A,B,C]=seg[sd[j]+k];p.fromArray(pos,i*3);let best=9,s=0;for(const[P0,P1,o]of[[A,B,0],[B,C,.5]]){d.subVectors(P1,P0);const L=d.lengthSq(),t=cl(a.subVectors(p,P0).dot(d)/L,o?0:-.4,o?1.8:1),q=a.copy(P0).addScaledVector(d,t).distanceTo(p);if(q<best){best=q;s=o+t*.5}}aL[i*3]=s}}
 const v3=(...a)=>({value:V(...a)}),v4=(...a)=>({value:new T.Vector4(...a)}),v1=x=>({value:x}),co=a=>({value:new T.Color(...a)});
 const u={uGl:v1(0),uT:v1(0),uHeat:v1(0),uDim:v1(1),uCut:v1(-99),uHolo:v1(0),uFade:v1(1),uMan:v1(0),uFin:v1(1),uNS:v1(1),uDis:{value:new T.Vector2(3,0)},uScan:{value:new T.Vector2(0,0)},uDisC:co([1,1,1]),uSk:co([1,1,1]),uRim:v4(1,1,1,0),uMask:v1(mk),uTop:v1(blank()),uBot:v1(blank()),uTopP:v1(blank()),uBotP:v1(blank()),uFr:v1(blank()),uBk:v1(blank()),uTB:v4(-.13,1.02,.26,.34),uBB:v4(0,0,1,1),uCl:v4(0,0,0,0),uRo:v4(.86,.86,.3,.3),uTS:{value:new T.Vector2(4.4,4.4)},uShoe:co([-1,0,0]),uFace:v1(blank()),uFOn:v1(0),uFM:v1(new T.Matrix3()),uFG:co([1,1,1]),uTone:co(M.tone),uAvT:co(M.top),uAvB:co(M.bot),uSkL:v1(M.hl),uHairC:co([-1,0,0]),uEyeC:co([-1,0,0]),uLen:v4(-1,-1,0,0),...G};
 const geos=[],mats=[],dep=depthM(),add=(k,own,o={},ord=0)=>{const q=h.g.find(x=>x[0]==k);if(!q)return;const e=new T.BufferGeometry();for(const a in g.attributes)e.setAttribute(a,g.attributes[a]);e.setIndex(g.index);e.setDrawRange(q[1],q[2]);const m=new T.ShaderMaterial({vertexShader:PV,fragmentShader:PF,uniforms:{...u,...own},defines:{KIND:o.kind,CUT:o.cut||'.5'},side:o.kind==2?T.DoubleSide:T.FrontSide,transparent:!!o.tr,depthWrite:!o.tr,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.OneFactor,blendDstAlpha:T.OneMinusSrcAlphaFactor}),x=new T.SkinnedMesh(e,m);x.bind(sk,new T.Matrix4());x.frustumCulled=false;x.renderOrder=ord;x.dep=dep;x.solid=!o.tr;man.add(x);geos.push(e);mats.push(m);return x};
 const bm=add('body',{uMap:v1(b),uDat:v1(n)},{kind:0});add('head',{uMap:v1(hd),uDat:v1(hn),uMask:v1(hm)},{kind:1});if(hr){add('opacity',{uMap:v1(hr),uDat:v1(blank())},{kind:2,cut:'.62'});add('opacity',{uMap:v1(hr),uDat:v1(blank())},{kind:2,cut:'.02',tr:1},2)}
 for(const t of[b,n,hd,hn,mk,hm,hr])if(t){R.initTexture(t);await new Promise(r=>setTimeout(r,0))}
 const mx=new T.AnimationMixer(man),k=h.hip/mv.hip,act={},clip=c=>act[c]??=(()=>{const q=mv.c[c];if(!q)return act.idle;const tr=mv.n.map((x,i)=>x in ix?new T.QuaternionKeyframeTrack(`b${ix[x]}.quaternion`,q.t,q.q[i]):0).filter(Boolean);tr.push(new T.VectorKeyframeTrack(`b${ix.Pelvis}.position`,q.t,Float32Array.from(q.p,v=>v*k)));const a=mx.clipAction(new T.AnimationClip(c,q.d,tr));a.setLoop(LOOP1.test(c)?T.LoopRepeat:c=='win'?T.LoopOnce:T.LoopPingPong,Infinity);a.clampWhenFinished=true;return a})();
 let cur=null,rim=0;const swap=(q,t)=>{const o=u[q].value;if(o&&o!=t&&!o._keep)o.dispose();u[q].value=t};
 // the face: eyelids close, eyes look around, the mouth moves when talking
 const F={t:Math.random()*3,bl:0,nx:1+Math.random()*3,gx:0,gy:0,tx:0,ty:0,gt:0,talk:0,jaw:0,sm:.25,sleep:0},rest={},qh=new T.Quaternion,qa=new T.Quaternion,qb=new T.Quaternion,va=V(0,0,0),vb=V(0,0,0);
 const face=(n,ax,an,piv,dx=0,dy=0,dz=0)=>{const i=ix[n];if(i==null)return;const o=bones[i],r=rest[n]??=(()=>{const pi=h.b[i][0],pm=RM[pi],pq=new T.Quaternion,pp=V(0,0,0);pm.decompose(pp,pq,V(0,0,0));const wp=V(0,0,0),wq=new T.Quaternion;RM[i].decompose(wp,wq,V(0,0,0));return{pp,iq:pq.clone().invert(),wp,wq}})();qa.setFromAxisAngle(va.set(...ax),an);vb.copy(r.wp);if(piv)vb.sub(piv).applyQuaternion(qa).add(piv);vb.x+=dx;vb.y+=dy;vb.z+=dz;o.position.copy(vb.sub(r.pp).applyQuaternion(r.iq));o.quaternion.copy(r.iq).multiply(qb.copy(qa).multiply(r.wq))};
 const eL=bp('L Eye'.replace(' ','')),eR=bp('REye'),jw=bp('MJaw');
 const alive=dt=>{F.t+=dt;if(F.sleep)F.bl=1;else{if(F.t>F.nx){F.nx=F.t+(Math.random()<.18?.22:2+Math.random()*4);F.b0=F.t}const q=F.t-(F.b0??-9);F.bl=q<.07?q/.07:q<.10?1:q<.24?1-(q-.10)/.14:0}if(F.t>F.gt){F.gt=F.t+.7+Math.random()*2.4;const f=Math.random()<.62;F.tx=f?0:(Math.random()-.5)*.5;F.ty=f?0:(Math.random()-.5)*.22}F.gx+=(F.tx-F.gx)*Math.min(1,dt*26);F.gy+=(F.ty-F.gy)*Math.min(1,dt*26);
  const X=[1,0,0],a=.52*F.bl+F.gy*-.25;for(const[s,e]of[['L',eL],['R',eR]]){face(s+'EyeBlinkTop',X,a,e);face(s+'EyeBlinkBottom',X,-.12*F.bl-F.sm*.05,e);const i=ix[s+'Eye'],o=bones[i];o.quaternion.copy(rest['e'+s]??=o.quaternion.clone());qa.setFromAxisAngle(va.set(0,1,0),F.gx*.55);qb.setFromAxisAngle(va.set(1,0,0),F.gy*.5);const pm=RM[h.b[i][0]],pq=rest['q'+s]??=new T.Quaternion().setFromRotationMatrix(pm);qh.copy(pq).invert().multiply(qa.multiply(qb)).multiply(pq);o.quaternion.premultiply(qh)}
  const tk=F.talk?cl(.45+.55*Math.sin(F.t*21)+.4*Math.sin(F.t*34.7+1)+.3*Math.sin(F.t*9.1),0,1.2):0;F.jaw+=(tk*F.talk-F.jaw)*Math.min(1,dt*22);const j=F.jaw*.075;face('MJaw',X,j,jw);const S=F.sm;for(const[s,d]of[['L',1],['R',-1]]){face(s+'MouthCorner',X,j*.5,jw,d*(.0042*S-.0014*F.jaw),.0034*S,-.001*S);face(s+'Cheek',X,0,null,d*.0010*S,.0028*S,.0012*S);face(s+'MouthBottom',X,j,jw);face(s+'OuterEyebrow',X,0,null,0,.0012*(P.brow||0),0);face(s+'InnerEyebrow',X,0,null,0,.0020*(P.brow||0),0)}face('MBottomLip',X,j,jw);face('MTongue',X,j*.8,jw)};
 // poses: hands and feet are pulled to where the pose wants them, the rest of the body follows
 const gp=(o,v)=>v.setFromMatrixPosition(o.matrixWorld),A3=[V(0,0,0),V(0,0,0),V(0,0,0),V(0,0,0),V(0,0,0),V(0,0,0),V(0,0,0)],turnW=(o,q)=>{o.parent.getWorldQuaternion(qh);qa.copy(qh).invert().multiply(q).multiply(qh);o.quaternion.premultiply(qa);o.updateMatrixWorld(true)};
 const limb=(a,b,c,tg,pole,w)=>{const A=bones[ix[a]],B=bones[ix[b]],D=bones[ix[c]],[p0,p1,p2,d,e,n,x]=A3;gp(A,p0);gp(B,p1);gp(D,p2);const l1=p0.distanceTo(p1),l2=p1.distanceTo(p2);x.copy(p2).lerp(tg,w);d.subVectors(x,p0);const L=Math.min(d.length(),(l1+l2)*.998);d.normalize();const ca=cl((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1),sa=Math.sqrt(1-ca*ca);e.subVectors(p1,p0);e.addScaledVector(d,-e.dot(d)).normalize();n.copy(pole).addScaledVector(d,-pole.dot(d)).normalize();e.lerp(n,w).addScaledVector(d,-e.dot(d)).normalize();n.copy(p0).addScaledVector(d,ca*l1).addScaledVector(e,sa*l1);const q=new T.Quaternion().setFromUnitVectors(va.subVectors(p1,p0).normalize(),vb.subVectors(n,p0).normalize());turnW(A,q);gp(B,p1);gp(D,p2);e.copy(p0).addScaledVector(d,L);q.setFromUnitVectors(va.subVectors(p2,p1).normalize(),vb.subVectors(e,p1).normalize());turnW(B,q)};
 const P={id,key,h,root,man,u,bones,sk,ix,mesh:bm,geo:g,pos,nor,dn,si,sw,uv,aL,BP,M,F,yaw:0,vel:0,base:0,speed:c=>mv.c[c].sp*k,dur:c=>mv.c[c].d,has:c=>c in mv.c,
  play(c,f=.35,at){if(P.dead)return P;const a=clip(c);if(cur==a)return P;a.reset();if(at!=null)a.time=at;a.enabled=true;a.setEffectiveWeight(1).play();if(cur&&f)a.crossFadeFrom(cur,f,false);else if(cur)cur.stop();cur=a;P.now=c;return P},
  pace(s){cur?.setEffectiveTimeScale(s);return P},
  // pose data: see poses.js. w goes 0..1
  pose(o,f=.5){P.po=o||null;P.pf=f;if(o&&!P.pc)P.pc={w:0,s:{}};return P},
  update(dt){mx.update(dt);u.uT.value+=dt;if(P.auto!==0){rim*=Math.exp(-dt*3.2);u.uRim.value.w=rim+(P.base||0)}if(P.now=='win'&&act.win.time>=mv.c.win.d-.4)P.play('idle',.5);if(!P.held){P.yaw+=P.vel;P.vel*=Math.exp(-dt*3.4)}if(P.pc)bend(dt);alive(dt)},
  flash(c,p){const q=new T.Color(c);u.uRim.value.set(q.r,q.g,q.b,rim=Math.min(3,rim*.6+p*.7))},
  rim(c,p){const q=new T.Color(c);P.base=p*.7;u.uRim.value.set(q.r,q.g,q.b,p*.7)},
  // a look: null keeps the clothes this person came in. pt = woven pattern, img = fabric cut from a photo, print = the picture on the front, len = sleeve and leg length
  look(L){L=L||{};const f=x=>FAB[x?.f]||FAB.matte;u.uCl.value.set(L.top&&!L.top.scan?(L.top.print?2:1):0,L.bot?1:0,L.scan||L.top?.scan?1:0,L.top?.scan?1:0);u.uRo.value.set(f(L.top)[0],f(L.bot)[0],f(L.top)[1],f(L.bot)[1]);if(L.top&&!L.top.scan){swap('uTop',img(L.top.img||STAGE.pat(L.top.pt),{mir:!!L.top.img}));u.uTS.value.x=L.top.s||(L.top.img?5.2:4.4);if(L.top.print)swap('uTopP',img(L.top.print,{clamp:1}))}if(L.bot){swap('uBot',img(L.bot.img||STAGE.pat(L.bot.pt),{mir:!!L.bot.img}));u.uTS.value.y=L.bot.s||(L.bot.img?5.2:4.4)}L.shoe?u.uShoe.value.set(L.shoe):u.uShoe.value.setRGB(-1,0,0);const a=L.len||[];u.uLen.value.set(a[0]==null?-1:Math.max(.13,a[0]),a[1]==null?-1:Math.max(.27,a[1]),0,0);u.uNS.value=L.scan||L.top?.scan?.8:1;P.L=L;P.fitting();return P},
  // body shape and sleeve lengths move the points of the body itself
  fitting(){const B=P.B||{},L=P.L||{},len=u.uLen.value,arr=g.attributes.position.array;arr.set(pos);const w=B.w||0,sh=B.s||0,hp=B.h||0,ws=B.t||0,bs=mkOf();const hy=h.hip,ny=bp('Neck').y,G1=(y,c,r)=>Math.exp(-(((y-c)/r)**2)),wy=hy+(ny-hy)*.32,cy=hy+(ny-hy)*.72;
   for(let i=0;i<h.v;i++){const x=pos[i*3],y=pos[i*3+1],z=pos[i*3+2],k=aL[i*3+1],s=aL[i*3];let d=0;if(!k){d=(w*.030+ws*-.016)*G1(y,wy,.13)+(w*.020+hp*.016)*G1(y,hy-.02,.11)+(w*.013+sh*.010)*G1(y,cy,.10)+w*.004*G1(y,ny+.05,.05);if(y>ny+.06)d+=w*.0028*G1(y,h.mo+.01,.045)}else if(k==1)d=(w*.007+sh*.006)*(1-cl(s)*.75)*(s<1.02?1:0);else d=(w*.013+hp*.008)*(1-cl(s)*.7)*(s<.96?1:0);
    let q=null;if(bs){const t=bs[i*3],b2=bs[i*3+1];if(k==1&&len.x>=0){if(s>len.x&&t>.5&&s<1.25)q=thin(s,i,1);else if(s<len.x&&t<.5&&s<1.02)q=grow(s,i,1,bs)}if(k==2&&len.y>=0){if(s>len.y&&b2>.5&&s<1.25)q=thin(s,i,2);else if(s<len.y&&b2<.5&&bs[i*3+2]<.5&&s<1.03)q=grow(s,i,2,bs)}const f=(t>.5?L.fit?.[0]:b2>.5?L.fit?.[1]:0)||0;if(f&&s<.97)d+=f*.010}
    if(q){const e=1+d*9;arr[i*3]=va.x+q.x*e;arr[i*3+1]=va.y+q.y*e;arr[i*3+2]=va.z+q.z*e}else if(d){arr[i*3]=x+dn[i*3]*d;arr[i*3+1]=y+dn[i*3+1]*d*.35;arr[i*3+2]=z+dn[i*3+2]*d}}if(P.W)P.W(arr);g.attributes.position.needsUpdate=true;P.tall=1+(B.y||0)*.06;man.scale.setScalar(P.tall)},
  shape(B){P.B=B;P.fitting();return P},
  scan(o){swap('uFr',img(o.front,{mir:1}));swap('uBk',img(o.back||o.front,{mir:1}));g.attributes.suv.array.set(o.suv);g.attributes.sfw.array.set(o.sfw);g.attributes.suv.needsUpdate=g.attributes.sfw.needsUpdate=true},
  skin(c){c?u.uSk.value.setRGB(...c):u.uSk.value.setRGB(1,1,1);return P},hair(c){c?u.uHairC.value.set(c):u.uHairC.value.setRGB(-1,0,0);return P},eyes(c){c?u.uEyeC.value.set(c):u.uEyeC.value.setRGB(-1,0,0);return P},
  get tone0(){return M.tone.map(v=>Math.pow(v,1/2.2)*255)},
  mask(f){if(!f){u.uFOn.value=0;P.skin(null);P.W=null;return}const x=new T.DataTexture(f.d,f.w,f.h);x.colorSpace=T.SRGBColorSpace;x.magFilter=x.minFilter=T.LinearFilter;x.needsUpdate=true;swap('uFace',x);const[a,b,w,h2]=f.box;u.uFM.value.set(1/w,0,-a/w,0,1/h2,-b/h2,0,0,1);u.uFG.value.setRGB(f.s,f.s,f.s);u.uFOn.value=2;P.skin(f.k)},
  at(b,o=V(0,0,0)){return bones[ix[b]].getWorldPosition(o)},
  // the sharper pictures, only for the person you are looking at
  async sharp(){if(P.sh||lite||P.dead)return;P.sh=1;const n=++shN;try{for(const[f,k,un,o]of[['b2',0,'uMap',{srgb:1,an:8}],['h2',1,'uMap',{srgb:1,an:8}],['n',0,'uDat',{red:1}],['i',1,'uDat',{red:1}]]){const t=await tex(`people/${id}_${f}.webp`,o);if(P.dead||!P.sh||n!=shN){t.dispose();return}R.initTexture(t);(P.big??=[]).push(t);for(const m of mats)if(m.defines.KIND==k)m.uniforms[un].value=t;await new Promise(r=>setTimeout(r,60))}}catch{}},
  soft(){P.sh=0;if(!P.big)return;for(const m of mats){const k=m.defines.KIND;if(k<2){m.uniforms.uMap.value=k?hd:b;m.uniforms.uDat.value=k?hn:n}}P.big.forEach(t=>t.dispose());P.big=null},
  clear(){Object.assign(P,{base:0,auto:1,yaw:0,vel:0,held:0,brow:0});Object.assign(F,{talk:0,sm:.25,sleep:0});rim=0;u.uGl.value=u.uHeat.value=u.uHolo.value=u.uMan.value=0;u.uFade.value=1;u.uCut.value=-99;u.uDis.value.set(3,0);u.uScan.value.y=0;u.uDim.value=1;u.uRim.value.w=0;root.visible=true;root.position.set(0,0,0);root.rotation.set(0,0,0);root.scale.setScalar(1);man.position.set(0,0,0);man.rotation.set(0,0,0);if(P.pc){P.pc.w=0;P.po=null}return P},
  free(){P.dead=1;root.removeFromParent();mx.stopAllAction();mx.uncacheRoot(man);geos.forEach(x=>x.dispose());g.dispose();mats.forEach(x=>x.dispose());dep.dispose();sk.dispose();P.big?.forEach(t=>t.dispose());for(const x of[b,n,hd,hn,mk,hm,hr])x?.dispose();for(const q of['uTop','uBot','uTopP','uBotP','uFr','uBk','uFace'])u[q].value?.dispose();for(const m of mats)m.uniforms.uDat.value?.dispose();P.pos=P.nor=P.dn=P.si=P.sw=P.uv=P.aL=null}};
 // what was cloth on this body at every point
 let mkA=null;const mkOf=()=>mkA||(MK[id]?mkA=(()=>{const m=MK[id],a=new Float32Array(h.v*3);for(let i=0;i<h.v;i++){const x=Math.min(127,uv[i*2]*128/65536|0),y=Math.min(127,uv[i*2+1]*128/65536|0),q=(y*128+x)*4,s=Math.min(m[q],m[q+1]);a[i*3]=(m[q]-s)/255;a[i*3+1]=(m[q+1]-s)/255;a[i*3+2]=s/255}return a})():null);
 if(M.m&&!MK[id]){const im=new Image;im.src=`people/${id}_m.webp`;try{await im.decode();const c=document.createElement('canvas');c.width=c.height=128;const q=c.getContext('2d',{willReadFrequently:true});q.drawImage(im,0,0,128,128);MK[id]=q.getImageData(0,0,128,128).data;im.src=''}catch{}}
 const ax={},rv=V(0,0,0),rad=(s,i,k)=>{const sd=h.n[si[i*4]][0]=='L'?'L':'R',K=sd+k,J=ax[K]??=k==1?[bp(sd+' UpperArm'),bp(sd+' Forearm'),bp(sd+' Hand')]:[bp(sd+' Thigh'),bp(sd+' Calf'),bp(sd+' Foot')],[P0,P1]=s<.5?[J[0],J[1]]:[J[1],J[2]];va.lerpVectors(P0,P1,s<.5?s*2:(s-.5)*2);rv.set(pos[i*3]-va.x,pos[i*3+1]-va.y,pos[i*3+2]-va.z);return rv.length()},bare=(s,k)=>{const w=k==1?[.050,.041,.026]:[.086,.056,.036],t=cl(s);return(t<.5?mix(w[0],w[1],t*2):mix(w[1],w[2],(t-.5)*2)+(k==1?.007:.013)*Math.sin(cl((t-.5)*2.4)*Math.PI))*(M.g=='m'?1:.86)},
 // a long sleeve or trouser leg becomes a bare arm or leg; a short one grows as loose as it already is
 thin=(s,i,k)=>{const r=rad(s,i,k);return rv.multiplyScalar(Math.min(r,bare(s,k)*(s>.96?.86:1))/(r||1))};let HM=null;const hem=(k,bs)=>{HM??={};return HM[k]??=(()=>{const l=[];for(let i=0;i<h.v;i++)if(aL[i*3+1]==k&&bs[i*3+(k==1?0:1)]>.5&&aL[i*3]<1.05)l.push([aL[i*3],i]);if(l.length<40)return{s:0,r:bare(0,k)};l.sort((a,b)=>a[0]-b[0]);const s0=l[Math.floor(l.length*.965)][0],m=l.filter(x=>x[0]>s0-.09&&x[0]<=s0+.01).map(x=>rad(x[0],x[1],k)).sort((a,b)=>a-b);return{s:s0,r:m[Math.floor(m.length*.6)]||bare(s0,k)}})()},grow=(s,i,k,bs)=>{const H=hem(k,bs),r=rad(s,i,k),e=mix(H.r*.93,k==1?.036:.062,cl((s-H.s)/(1-H.s)));return rv.multiplyScalar(mix(r,Math.max(r+.004,Math.min(e,r+.045)),sm(H.s-.03,H.s+.05,s))/(r||1))};
 const bend=dt=>{const c=P.pc,o=P.po,sp=1-Math.exp(-dt*(7/Math.max(.15,P.pf*2)));c.w+=((o?1:0)-c.w)*sp;if(c.w<.004){if(!o)c.w=0;return}if(o)for(const k in o){const v=o[k];if(!Array.isArray(v))continue;const q=c.s[k];if(!q||c.w<.02)c.s[k]=v.slice();else for(let i=0;i<v.length;i++)q[i]+=(v[i]-q[i])*sp}const s=c.s,W=c.w,H=h.hip/.93,yw=root.rotation.y;root.updateMatrixWorld(true);const toW=(a,out)=>man.localToWorld(out.set(a[0]*H,a[1]*H,a[2]*H));const E=(n,a,k=1)=>{if(!a)return;const o2=bones[ix[n]];if(!o2)return;const q=new T.Quaternion().setFromEuler(new T.Euler(a[0]*W*k,a[1]*W*k,a[2]*W*k));man.getWorldQuaternion(qb);turnW(o2,qb.clone().multiply(q).multiply(qb.clone().invert()))};
   const pe=bones[ix.Pelvis];if(s.hip){pe.position.x+=s.hip[0]*W*H;pe.position.y+=s.hip[1]*W*H;pe.position.z+=s.hip[2]*W*H;pe.updateMatrixWorld(true)}E('Pelvis',s.pel);E('Spine1',s.sp,.5);E('Spine2',s.sp,.5);E('Head',s.hd);
   const pl=V(0,0,0),tg=V(0,0,0),dir=(a,o2)=>o2.set(a[0],a[1],a[2]).applyQuaternion(man.getWorldQuaternion(qb));for(const d of['L','R']){const f=s['f'+d];if(f){const ft=bones[ix[d+' Foot']];ft.getWorldQuaternion(qb);const keep=qb.clone();limb(d+' Thigh',d+' Calf',d+' Foot',toW(f,tg),dir(f.length>5?f.slice(3):[d=='L'?.25:-.25,0,1],pl),W);ft.parent.getWorldQuaternion(qh);const wq=qh.invert().multiply(keep);ft.quaternion.copy(wq);ft.updateMatrixWorld(true);if(s['t'+d])E(d+' Foot',s['t'+d])}const a=s['h'+d];if(a){limb(d+' UpperArm',d+' Forearm',d+' Hand',toW(a,tg),dir(a.length>5?a.slice(3):[d=='L'?.6:-.6,-.5,-.6],pl),W);if(s['w'+d])E(d+' Hand',s['w'+d])}if(s['g'+d]!=null){}}};
 P.play('idle',0,Math.random()*4);P.fitting();return P};
const MK={};let shN=0;

// drawing
let R,S,C,el=null,W=0,HH=0,q=1,on=false,raf=0,last=0,slow=0,fast=0,cast=[],mode='turn',clock=0,frame=null,view=null,lost=0,lite=false,thrift=0,shRT,rfRT,floor,LCam,onlost=null;const cv=()=>R.domElement,hooks={pre:[],post:[]};
const FV='varying vec3 w;varying vec4 c;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;c=projectionMatrix*viewMatrix*p;gl_Position=c;}';
const FF=`#define TAPS 14
varying vec3 w;varying vec4 c;uniform vec4 uFt[6];uniform float uA,uRf,uRL,uCt;uniform sampler2D uRe;uniform vec3 uShC;
`+SHADOW+`void main(){float d=length(w.xz),s=1.-shade(w,3.2);s*=uA;float k=0.;for(int i=0;i<6;i++){vec2 q=(w.xz-uFt[i].xy)/vec2(uFt[i].z);k+=uFt[i].w*exp(-dot(q,q));}s=1.-(1.-s)*(1.-min(.82,k*uCt));s*=smoothstep(3.4,1.2,d);
vec4 r=vec4(0.);if(uRf>0.){vec2 u=c.xy/c.w*.5+.5;r=(textureLod(uRe,u,uRL)*.6+textureLod(uRe,u+vec2(.004,.0),uRL+1.)*.4)*uRf*smoothstep(2.4,.6,d);}
gl_FragColor=vec4(r.rgb+uShC*s*(1.-r.a),1.-(1.-s)*(1.-r.a*.55));}`;
const init=()=>{if(R)return R;R=new T.WebGLRenderer({antialias:true,alpha:true,stencil:true,powerPreference:'high-performance'});R.setClearColor(0,0);R.autoClear=true;R.outputColorSpace=T.LinearSRGBColorSpace;R.setPixelRatio(1);lite=(navigator.deviceMemory||8)<4||R.capabilities.maxTextureSize<8192;MAX=lite?2:3;Q1=q=Math.min(lite?1.5:2,devicePixelRatio||1);cv().style.cssText='position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none';cv().setAttribute('aria-hidden','true');
 cv().addEventListener('webglcontextlost',e=>{e.preventDefault();lost++;const c=cv();c.remove();for(const k in people)delete people[k];cast=[];view=null;frame=null;for(const k in envs)delete envs[k];R=null;S=null;W=HH=0;onlost?.(lost)});
 S=new T.Scene();C=new T.PerspectiveCamera(22,1,.1,60);const dt=new T.DepthTexture(1024,1024,T.UnsignedIntType);dt.compareFunction=T.LessEqualCompare;dt.magFilter=dt.minFilter=T.LinearFilter;shRT=new T.WebGLRenderTarget(1024,1024,{depthTexture:dt,depthBuffer:true,generateMipmaps:false});G.uSh.value=dt;LCam=new T.OrthographicCamera(-1.3,1.3,1.3,-1.3,.1,9);
 rfRT=new T.WebGLRenderTarget(256,512,{generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,samples:0});G.uEnv.value=blank();
 floor=new T.Mesh(new T.PlaneGeometry(9,9),new T.ShaderMaterial({vertexShader:FV,fragmentShader:FF,transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.OneFactor,blendDstAlpha:T.OneMinusSrcAlphaFactor,uniforms:{uSh:G.uSh,uSM:G.uSM,uShR:G.uShR,uFt:{value:Array.from({length:6},()=>new T.Vector4(9,9,1,0))},uA:{value:.5},uRf:{value:0},uRL:{value:1.4},uRe:{value:rfRT.texture},uShC:{value:V(.02,.02,.04)},uCt:{value:1}}}));floor.rotation.x=-Math.PI/2;floor.renderOrder=-20;S.add(floor);R.setRenderTarget(shRT);R.clear();R.setRenderTarget(null);return R};
const size=(w,h)=>{if(w==W&&h==HH)return;W=w;HH=h;R.setSize(w,h,false);const k=Math.max(3,Math.max(w,h)/640);rfRT.setSize(Math.max(8,Math.round(w/k)),Math.max(8,Math.round(h/k)))};
const swapM=(f)=>{const o=[];for(const p of cast)p.man.traverse(x=>{if(x.isMesh){o.push([x,x.material,x.visible]);f(x)}});return()=>{for(const[x,m,v]of o){x.material=m;x.visible=v}}};
const shadows=()=>{const r=cast.length>1?1.75:1.25,c=V(0,.95,0);LCam.left=LCam.bottom=-r;LCam.right=LCam.top=r;LCam.position.copy(c).addScaledVector(G.uL.value,4.4);LCam.lookAt(c);LCam.updateProjectionMatrix();LCam.updateMatrixWorld(true);G.uSM.value.multiplyMatrices(LCam.projectionMatrix,LCam.matrixWorldInverse);G.uShR.value=.0075*1.25/r;const back=swapM(x=>{x.solid?x.material=x.dep:x.visible=false}),f=floor.visible,ex=hideFx();floor.visible=false;R.setRenderTarget(shRT);R.clear();R.render(S,LCam);back();floor.visible=f;ex()};
const hideFx=()=>{const l=S.children.filter(o=>o.fx&&o.visible);l.forEach(o=>o.visible=false);return()=>l.forEach(o=>o.visible=true)};
const mirC=new T.PerspectiveCamera,FL=new T.Matrix4().makeScale(1,-1,1);
const mirror=()=>{const u=floor.material.uniforms;if(!(u.uRf.value>0)||!floor.visible)return;const cm=C;mirC.copy(cm,false);mirC.matrixAutoUpdate=false;mirC.matrixWorldAutoUpdate=false;mirC.matrixWorldInverse.multiplyMatrices(cm.matrixWorldInverse,FL);mirC.matrixWorld.copy(mirC.matrixWorldInverse).invert();mirC.projectionMatrix.copy(cm.projectionMatrix);G.uMir.value=1;const back=swapM(x=>{x._s=x.material.side;x.material.side=T.DoubleSide}),ex=hideFx();floor.visible=false;R.setRenderTarget(rfRT);R.clear();R.render(S,mirC);for(const p of cast)p.man.traverse(x=>{if(x.isMesh)x.material.side=x._s});back();ex();floor.visible=true;G.uMir.value=0};
const feetAt=()=>{const l=floor.material.uniforms.uFt.value;let i=0;const v=V(0,0,0);for(const p of cast)if(p.root.visible&&i<5)for(const s of['L','R']){p.at(s+' Foot',v);const y=Math.max(0,v.y-.09);l[i++].set(v.x+Math.sin(p.root.rotation.y)*.05,v.z+Math.cos(p.root.rotation.y)*.05,.13+y*.5,.75*Math.exp(-y*9)*p.u.uFade.value)}for(;i<6;i++)l[i].set(9,9,1,0)};
const render=()=>{if(!R)return;if(view){view.cam.aspect=W/HH;if(view.off!=null&&el){const h=el.clientHeight,w=el.clientWidth;view.cam.setViewOffset(w,h,Math.round(view.offx||0),Math.round(view.off),w,h)}else view.cam.updateProjectionMatrix();R.setRenderTarget(null);R.clear();view.pre?.(R,W,HH);R.setRenderTarget(null);R.render(view.scene,view.cam);return}if(!cast.length){R.setRenderTarget(null);R.clear();return}S.updateMatrixWorld(true);if(cast.length){feetAt();shadows();for(const f of hooks.pre)f(R);mirror()}R.setRenderTarget(null);R.clear();R.render(S,C)};
// the camera is the one the place was photographed with. a layout only says where the feet and the head go, and what is sideways of the middle
let box=[.13,.67],shift=0,zoom=0,zt=0;const LAY={s:1,y0:0,x:0};
const fit=(w,h,fb,ft,o={})=>{const Hm=(o.tall||1.78),z=o.z||0;let s=(ft-fb)*h/Hm,y0=fb*h/s;if(z){const s2=mix(s,s*2.5,z),ey=(cast[0]?.h.eR[1]??1.64)*(cast[0]?.tall||1);y0=mix(fb*h/s,.60*h/s2-ey,z);s=s2}Object.assign(LAY,{s,y0,w,h});const hc=1.32,d=6.4,n=.5,k=n/d,sx=(o.x??shift)*w/s;C.position.set(0,hc,d);C.rotation.set(0,0,0);C.near=n;C.far=40;C.updateMatrixWorld(true);const t=(h/s-y0-hc)*k,b=(-y0-hc)*k;C.projectionMatrix.makePerspective((-w/2/s-sx)*k,(w/2/s-sx)*k,t,b,n,40);C.projectionMatrixInverse.copy(C.projectionMatrix).invert()};
const step=(dt,dry)=>{clock+=dt;if(!W||!R)return;if(!view){if(mode=='turn'&&cast.length){const p=cast[0];if(zt&&!p.held&&Math.abs(p.vel)<.0004)p.yaw+=(Math.round(p.yaw/6.2832)*6.2832-p.yaw)*.08;zoom+=(zt-zoom)*Math.min(1,dt*8);p.root.rotation.y=p.yaw+(P0.face||0)}fit(W/q,HH/q,box[0],box[1],{z:zoom,tall:P0.tall})}frame?.(dt);for(const p of cast)p.update(dt);for(const f of hooks.post)f(dt);dry||render()};
const P0={face:0,tall:0};
const loop=n=>{raf=on?requestAnimationFrame(loop):0;const e=(n-last)/1e3||.016,dt=Math.min(.05,e);last=n;if(!on||!el||!R||document.hidden)return;const w=el.clientWidth,h=el.clientHeight;if(!w||!h)return;size(Math.max(2,Math.round(w*q)),Math.max(2,Math.round(h*q)));
 // too slow for this phone: draw a little less sharp, never blocky
 // measured in real time, so a weak phone is helped within seconds. in a city it also draws fewer far houses, trees and shadows.
 // when it runs well again the sharpness comes back, but not over and over
 slow+=((e>.038?1:0)-slow)*Math.min(.25,Math.max(.04,e*1.2));good=e<.022?good+e:Math.max(0,good-e*2);if(good>5&&fails<2&&(q<Q1||thrift)){good=0;upT=n/1e3;if(thrift)thrift--;else q=Math.min(Q1,q*1.25)}if(slow>.75&&n/1e3-fast>2){fast=n/1e3;slow=0;if(fast-upT<8)fails++;const lo=Math.min(1.25,devicePixelRatio||1);if(q>lo)q=Math.max(lo,q*.8);else if(view&&thrift<3)thrift++;else if(!view&&floor.material.uniforms.uRf.value>0){noRf=1;floor.material.uniforms.uRf.value=0}else if(q>.75)q=Math.max(.75,q*.85)}try{step(dt)}catch(x){console.warn('stage',x.message);if(++errs>40)on=false}};let errs=0,noRf=0,good=0,fails=0,upT=-99,Q1=2;
// hold a person and move sideways to turn them, everywhere in the app
const spinOn=e=>{if(e._t)return;e._t=1;let d=null;const pick=x=>{if(mode=='duo'&&cast.length>1){const r=e.getBoundingClientRect();return x.clientX-r.left<r.width/2?cast[0]:cast[1]}return mode=='turn'?cast[0]:null};
 e.addEventListener('pointerdown',x=>{e._spun=0;const p=el==e&&!view&&pick(x);if(!p||x.target.closest('button,a,input,.talk'))return;d={x:x.clientX,y:x.clientY,p,id:x.pointerId,y0:p.yaw,on:0}});
 e.addEventListener('pointermove',x=>{if(!d||x.pointerId!=d.id)return;const dx=x.clientX-d.x;if(!d.on){if(Math.hypot(dx,x.clientY-d.y)<7)return;if(Math.abs(x.clientY-d.y)>Math.abs(dx)*1.3){d=null;return}d.on=1;d.p.held=1;e._spun=1;try{e.setPointerCapture(x.pointerId)}catch{}}const n=d.y0+dx/95;d.p.vel=(n-d.p.yaw)*.6;d.p.yaw=n});
 const up=()=>{if(d?.on)d.p.held=0;d=null};e.addEventListener('pointerup',up);e.addEventListener('pointercancel',up);e.addEventListener('keydown',x=>{const p=el==e&&!view&&cast[0];if(p&&mode=='turn'&&/Arrow(Left|Right)/.test(x.key)){p.vel+=x.key=='ArrowLeft'?-.05:.05;x.preventDefault()}})};
const attach=(e,o={})=>{init();if(el!=e||!cv().isConnected){el=e;o.after?o.after.after(cv()):e.prepend(cv())}spinOn(e)};
const put=(...a)=>{for(const p of cast)if(!a.includes(p)){S.remove(p.root);p.soft()}cast=a;for(const p of a){const r=people[p.key];if(r)r.used=performance.now();S.add(p.root)}trim()};
const turn=()=>{if(!cast.length)return;mode='turn';frame=null;view=null;for(const p of cast)p.clear();zoom=zt};
const setPlace=o=>{init();place=o;for(let i=0;i<9;i++)G.uSH.value[i].fromArray(o.sh,i*3);G.uL.value.fromArray(o.key.d).normalize();G.uLC.value.setRGB(...o.key.c);G.uExp.value=o.exp||1;const f=floor.material.uniforms;f.uA.value=o.fa??.45;f.uRf.value=noRf?0:o.rf||0;f.uRL.value=o.rl??1.6;f.uShC.value.fromArray(o.fc||[.02,.02,.04]);if(o.env){if(envs[o.env])G.uEnv.value=envs[o.env];else tex(o.env,{wrap:1,an:1}).then(t=>{envs[o.env]=t;if(place==o)G.uEnv.value=t}).catch(()=>0)}};const envs={};
const tint=(a,b,k=.5)=>{G.uC1.value.set(a).multiplyScalar(k);G.uC2.value.set(b||a).multiplyScalar(k)};
const snap=(w,h,o={})=>{init();const sz=[W,HH],p=cast[0],y=p.root.rotation.y,ps=p.root.position.clone(),vis=cast.map(c=>c.root.visible),v0=view,fv=floor.visible;view=null;size(w,h);cast.forEach((c,i)=>c.root.visible=i==0);p.root.rotation.y=o.turn??-.2;p.root.position.set(0,0,0);fit(w,h,o.fb??.035,o.ft??.965,{x:0,z:o.z||0});const ex=hideFx();floor.visible=!!o.floor;render();const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(cv(),0,0);ex();floor.visible=fv;p.root.rotation.y=y;p.root.position.copy(ps);cast.forEach((c,i)=>c.root.visible=vis[i]);view=v0;if(sz[0])size(...sz);return c};
return{maxP,forget:f=>{delete got[f];delete PACK[f]},T,V,cl,mix,sm,still,NOISE,LIGHT,G,LAY,hooks,init,load,attach,put,turn,snap,step,render,size,trim,fit,setPlace,tint,tex,img,open,lin,P0,pat:()=>document.createElement('canvas'),
 get S(){return S},get C(){return view?.cam||C},get el(){return el},get cast(){return cast},get W(){return W},get H(){return HH},get t(){return clock},get ok(){try{return!!init()}catch{return false}},get R(){return R},get place(){return place},get floor(){return floor},get lite(){return lite},get thrift(){return thrift},set thrift(v){thrift=v},get people(){return people},get made(){return made},
 set mode(m){mode=m},get mode(){return mode},set frame(f){frame=f},get frame(){return frame},set q(v){q=v},get q(){return q},set box(b){box=b},get box(){return box},set shift(v){shift=v},set view(v){view=v},get view(){return view},set onlost(f){onlost=f},
 zoom:z=>{zt=z},yaw:y=>{if(cast[0]){cast[0].yaw=y;cast[0].vel=0}},
 run:v=>{on=v;last=performance.now();if(v&&!raf)raf=requestAnimationFrame(loop);if(!v&&raf){cancelAnimationFrame(raf);raf=0}},get on(){return on},
 screen(v){const r=el.getBoundingClientRect(),p=v.clone().project(view?.cam||C);return[r.left+(p.x*.5+.5)*r.width,r.top+(.5-p.y*.5)*r.height,p.z]}}})();
