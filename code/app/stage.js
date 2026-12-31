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
const LIGHT=`uniform vec3 uSH[9];uniform sampler2D uEnv,uIrr;uniform vec3 uL,uLC;uniform float uExp,uLin;
vec2 eqr(vec3 d){return vec2(atan(d.x,-d.z)*.1591549+.5,acos(clamp(d.y,-1.,1.))*.3183099);}
vec3 irr(vec3 n){if(uLin>.5)return texture2D(uIrr,eqr(n)).rgb;return max(vec3(0.),uSH[0]+uSH[1]*n.y+uSH[2]*n.z+uSH[3]*n.x+uSH[4]*(n.x*n.y)+uSH[5]*(n.y*n.z)+uSH[6]*(3.*n.z*n.z-1.)+uSH[7]*(n.x*n.z)+uSH[8]*(n.x*n.x-n.y*n.y));}
vec3 env(vec3 d,float l){vec3 c=textureLod(uEnv,eqr(d),l).rgb;return uLin>.5?c:c*c*8.;}
vec3 tone(vec3 c){c*=uExp;float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p>=.76){float d=.24,n=1.-d*d/(p+d-.76);c*=n/p;float g=1.-1./(.15*(p-n)+1.);c=mix(c,vec3(n),g);}return mix(12.92*c,1.055*pow(max(c,vec3(0.)),vec3(.41667))-.055,step(.0031308,c));}
`;
const SHADOW=`uniform highp sampler2DShadow uSh;uniform mat4 uSM;uniform float uShR;
float shade(vec3 w,float r){vec4 p=uSM*vec4(w,1.);vec3 q=p.xyz*.5+.5;if(q.x<0.||q.y<0.||q.x>1.||q.y>1.||q.z>1.)return 1.;float a=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832,s=0.;for(int i=0;i<TAPS;i++){float f=sqrt((float(i)+.5)/float(TAPS)),t=a+float(i)*2.39996;s+=texture(uSh,vec3(q.xy+vec2(cos(t),sin(t))*f*r*uShR,q.z-.0012));}return s/float(TAPS);}
`;
const PV=`attribute vec4 suv,sv2;attribute vec2 sfw,sg2;attribute vec3 aL;varying vec4 vS3;varying vec2 vS4;varying vec3 vB,vBN,vN,vW,vP;varying vec2 vUv,vS2;varying vec3 vL;varying vec4 vS;uniform float uGl,uT,uDpt;uniform vec3 uNk;attribute float aNb;varying float vNb;
#if KIND==3
attribute vec2 aPP;attribute float aPt;uniform highp sampler2D uDsp;uniform float uDw,uDh,uTk,uIn,uHm[16];varying float vPt;
vec3 dsp(float i,int r){int k=int(i+.5);return texelFetch(uDsp,ivec2(k&63,(k>>6)+r),0).xyz;}
#endif
#if KIND==4
attribute float aCv,aPu;varying float vCv;uniform vec3 uFa;uniform vec4 uFd;
#endif
float h1(float n){return fract(sin(n*91.7)*4375.5);}
#include <skinning_pars_vertex>
void main(){vec3 objectNormal=normal,transformed=position;vUv=uv;vB=position;vBN=normal;vS=suv;vS2=sfw;vS3=sv2;vS4=sg2;vL=aL;vNb=aNb;
#if KIND==3
vPt=aPt;float hm=9.;if(uTk<9.){float ag=fract(atan(position.x,position.z)/6.28318+1.)*16.+15.5;int ai=int(ag);hm=mix(uHm[ai&15],uHm[(ai+1)&15],fract(ag));transformed-=normal*.011*smoothstep(hm-.030,hm+.006,position.y);}transformed-=normal*uIn;
#endif
#if KIND==4
vCv=aCv;
// where cloth lies over the skin, or ends on it, the skin goes a bit deeper: so it never comes through
transformed-=normal*.011*aPu*max(smoothstep(.10,.16,abs(position.x)),1.-smoothstep(.95,1.05,position.y));
#endif
#include <skinbase_vertex>
#include <skinnormal_vertex>
#if KIND==4
vec3 rp=transformed;
#endif
#include <skinning_vertex>
#if KIND==4
// a wrist that turns keeps its thickness: the usual bone math wrings it out like a towel
{float sg=rp.x<0.?-1.:1.;vec3 F=vec3(sg*uFa.x,uFa.yz),d=vec3(sg*uFd.x,uFd.yz);float a=dot(rp-F,d),m=abs(rp.x)>uFa.x-.01?smoothstep(.0,.06,a)*(1.-smoothstep(uFd.w+.015,uFd.w+.05,a)):0.;if(m>0.){vec3 c0=F+d*a;vec4 ax=bindMatrix*vec4(c0,1.);vec3 c=(bindMatrixInverse*((boneMatX*skinWeight.x+boneMatY*skinWeight.y+boneMatZ*skinWeight.z+boneMatW*skinWeight.w)*ax)).xyz,r=transformed-c;transformed=c+r*mix(1.,clamp(length(rp-c0)/max(.003,length(r)),1.,3.),m);}}
#endif
if(uGl>0.){float q=floor(transformed.y*11.),r=h1(q+floor(uT*17.)*3.1);transformed.x+=(r-.5)*uGl*step(1.-uGl*.75,h1(q*1.7+floor(uT*17.)))*.9;transformed.z+=(h1(r*9.)-.5)*uGl*.25;}
vP=transformed;vec4 w=modelMatrix*vec4(transformed,1.);vN=mat3(modelMatrix)*objectNormal;
#if KIND==3
if(uDw>.5){w.xyz+=(dsp(aPP.x,0)+dsp(aPP.y,0))*.5;vN=normalize(vN)+(dsp(aPP.x,int(uDh))+dsp(aPP.y,int(uDh)))*.5;}
#endif
vW=w.xyz;vec4 vp=viewMatrix*w;
#if KIND==3
vp.xyz*=1.+uDpt*(uTk<9.?smoothstep(uTk-.075,uTk-.045,position.y):smoothstep(.86,.98,position.y))/length(vp.xyz);
#elif KIND==1
vp.xyz*=1.+uNk.y*smoothstep(uNk.x+.045,uNk.x-.02,position.y)/length(vp.xyz);
#elif KIND==4
vp.xyz*=1.+(.007*(1.-smoothstep(uNk.z-.02,uNk.z+.05,abs(position.x)))+.017*(1.-smoothstep(.13,.20,abs(position.x)))*smoothstep(uNk.x-.30,uNk.x-.22,position.y))/length(vp.xyz);
#elif KIND==5
vp.xyz*=1.+uDpt*smoothstep(.012,.05,position.y)/length(vp.xyz);
#endif
gl_Position=projectionMatrix*vp;}`;
const PF=`#define TAPS 9
varying vec3 vB,vBN,vN,vW,vP;varying vec2 vUv,vS2,vS4;varying vec3 vL;varying vec4 vS,vS3;uniform sampler2D uFr2,uBk2;uniform float uCl2;
uniform sampler2D uMap,uDat,uMask,uTop,uBot,uTopP,uBotP,uFr,uBk,uFace;uniform float uGl,uT,uHeat,uDim,uCut,uHolo,uSkL,uFOn,uMir,uNS,uMan,uFin;uniform vec2 uDis,uScan;uniform vec3 uDisC,uSk,uShoe,uTone,uHairC,uC1,uC2,uEyeC,uAvT,uAvB;uniform vec4 uRim,uLen,uTB,uBB,uRo,uCl;uniform mat3 uFM;uniform vec3 uFG;uniform vec2 uTS;uniform float uFade,uBed;uniform vec4 uFi;
`+NOISE+LIGHT+SHADOW+`
varying float vNb;
#if KIND==3
varying float vPt;uniform vec4 uPC[10],uPM[10];uniform vec3 uTh,uZt;uniform float uGS,uWr,uTk,uPrn;uniform vec2 uClip;uniform vec4 uPB;
// what a cloth looks like from close by. c in centimeters, k: 0 plain 1 twill 2 jersey 3 rib 4 knit 5 fleece 6 leather 7 satin 8 cord 9 nylon 10 wool 11 canvas
float thr(vec2 c,float k){
 if(k<.5)return .5+.5*sin(c.x*130.)*sin(c.y*130.);
 if(k<1.5)return .55+.45*sin((c.x*.62+c.y)*78.)*(.6+.4*N2(vec2(c.x*20.,c.y*1.4)));
 if(k<2.5){float s=abs(fract(c.x*9.)-.5);return .35+.65*(1.-4.*s*s)*(.72+.28*sin(c.y*88.+s*7.));}
 if(k<3.5){float s=.5+.5*cos(c.x*15.7);return s*s*(3.-2.*s)*(.86+.14*sin(c.y*60.));}
 if(k<4.5){vec2 g=vec2(c.x/.56,c.y/.42);float s=fract(g.x)-.5,v=fract(g.y+abs(s)*1.5)-.5,z=(abs(s)-.25)*4.;return clamp((1.-3.4*v*v)*(1.-z*z*.85),0.,1.);}
 if(k<5.5)return N2(c*21.)*.5+N2(c*46.)*.5;
 if(k<6.5){float a=N2(c*7.),b=N2(c*15.+3.);return 1.-(abs(a-.5)*.9+abs(b-.5)*.8);}
 if(k<7.5)return .5+.5*N2(vec2(c.x*70.,c.y*3.));
 if(k<8.5)return pow(abs(sin(c.x*10.5)),.55)*(.9+.1*N2(c*30.));
 if(k<9.5){vec2 g=abs(fract(c*1.7)-.5);return .5+.12*sin(c.x*150.)*sin(c.y*150.)+.35*smoothstep(.47,.5,max(g.x,g.y));}
 if(k<10.5)return N2(c*17.)*.55+N2(c*39.)*.25+.2*(.5+.5*sin((c.x+c.y)*30.));
 return .5+.5*sin(c.x*66.)*sin(c.y*66.);}
const float TA[12]=float[12](.0035,.0060,.0060,.0300,.0420,.0110,.0120,.0012,.0260,.0030,.0075,.0055);
const float TP[12]=float[12](.05,.08,.11,.40,.42,.10,.16,.05,.30,.05,.12,.095);
#endif
#if KIND==4
varying float vCv;uniform vec3 uNail;
#endif
#if KIND==5
uniform vec4 uSC[8];uniform vec3 uSR[8];
#endif
vec3 gE=vec3(0.);
void body(){if(uBed>0.&&vP.y<uBed+.02*sin(vP.x*40.))discard;if(uCut>-50.){float v=vP.z-uCut;if(v<0.)discard;gE+=uDisC*smoothstep(.07,0.,v)*5.;}if(uDis.y>.5){float n=N2(vP.xy*24.)*.6+N2(vP.zy*62.)*.4,v=vP.y+n*.22-uDis.x;if(v>0.)discard;gE+=uDisC*(smoothstep(-.17,0.,v)*1.6+smoothstep(-.03,0.,v)*6.);}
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
 if(uCl.z>.5){float w=vS2.y*(1.-s)*mix(1.,t,uCl.w);vec3 F=texture2D(uFr,vS.xy).rgb,K=texture2D(uBk,vS.zw).rgb;A=mix(A,mix(K,F,smoothstep(-.14,.10,vS2.x))*mix(.92,.80,uLin)*mix(1.,.72+.34*D.a,uCl.w),w);ns*=mix(1.,.55,w);}
 if(uCl2>.5){float w=vS4.y*(1.-s)*b;vec3 F=texture2D(uFr2,vS3.xy).rgb,K=texture2D(uBk2,vS3.zw).rgb;A=mix(A,mix(K,F,smoothstep(-.14,.10,vS4.x))*mix(.92,.80,uLin)*(.72+.34*D.a),w);ns*=mix(1.,.55,w);}
 if(uShoe.r>=0.)A=mix(A,uShoe*clamp(.5+sqrt(lu)*1.05,.3,1.6),s);
 A*=1.-ed*.28;ro=mix(.90,.5,s);ro=mix(ro,uRo.x,t*step(.5,uCl.x));ro=mix(ro,uRo.y,b*step(.5,uCl.y));sh=mix(.22,.05,s);sh=mix(sh,uRo.z,t*step(.5,uCl.x));sh=mix(sh,uRo.w,b*step(.5,uCl.y));
 ro=mix(ro,.52,sk);ro=clamp(ro-D.b*.55*(1.-sk*.4),.12,1.);sp=mix(mix(.018,.04,s)+D.b*.07,.028,sk);sh*=1.-sk;
#elif KIND==1
 float l0=dot(A,vec3(.3,.59,.11)),tl=dot(uTone,vec3(.3,.59,.11));hr=texture2D(uMask,vUv).r;ey=smoothstep(.4,.6,vL.z);hr*=1.-ey;vec3 o=A;
 if(uHairC.r>=0.){float k=l0/max(.004,uHairC.b<-1.?1.:uSkL);A=mix(A,uHairC*clamp(k,.15,3.2),hr);}
 float sc=1.-hr;A=mix(A,A*uSk,sc*(1.-ey));A=mix(A,uTone*uSk*(.95+.10*N2(vB.xy*46.+vB.z*30.)),vNb*sc);
 if(uFOn>.5){vec3 q=uFM*vec3(vB.xy,1.);vec4 F=texture2D(uFace,q.xy);float w=smoothstep(.10,.45,vBN.z)*F.a*step(abs(q.x-.5),.5)*step(abs(q.y-.5),.5)*(1.-ey);A=mix(A,F.rgb*uFG,w);hr*=1.-w;}
 sk=(1.-hr)*(1.-ey);ro=mix(.50,.62,hr)-D.b*.35*sk;sp=mix(.028,.045,hr);sh=0.;
 // the iris keeps its color or gets a new one; the ball is wet and round
 if(ey>.01){ro=mix(ro,.10,ey);sp=mix(sp,.05,ey);ns*=1.-ey;ao=mix(ao,mix(.62,1.,D.a),ey);float ir=ey*smoothstep(.62,.40,l0)*smoothstep(.0,.02,l0);if(uEyeC.r>=0.)A=mix(A,uEyeC*(l0*2.6+.05),ir*step(.04,l0));A=mix(A,A*1.25+.01,ir);A=min(A,vec3(.78));if(uLin>.5){float lid=smoothstep(.62,-.05,Ng.y)*.62+.38;A*=mix(1.,lid*mix(.74,1.15,ir),ey);}}
#elif KIND==3
 ao=mix(.16,1.,clamp(D.b,0.,1.));vec2 cm=vUv*uGS,qA=vec2(0.);float pt=floor(vPt+.5),back=gl_FrontFacing?0.:1.;if(uMir>.5)back=1.-back;int pi=int(pt);if(vB.y>uTk+(pt>8.5?.005:.035))discard;if(uClip.x>0.&&(vB.z<-.055||abs(vB.x)>uClip.x-.036*smoothstep(uClip.y-.42,uClip.y-.29,vB.y)))discard;
 vec2 cdx=dFdx(cm),cdy=dFdy(cm),fw=abs(cdx)+abs(cdy);float dl=(1.-D.a)*.9,fy=fw.y;vec2 dg=vec2(dFdx(dl),dFdy(dl));vec3 tx=texture2D(uTop,cm/42.).rgb;
 vec4 pc=uPC[pi],pm=uPM[pi];float kf=pm.x;ro=pm.y;sh=pm.z;sp=.035+pm.w;ns=1.;
 if(pt<5.5||pt>8.5){
  A=pc.rgb;if(pc.a<.5)A*=tx;
  // a photo of a real piece, or a print on the chest
  if(uCl.z>.5){vec3 F=texture2D(uFr,vS.xy).rgb,K=texture2D(uBk,vS.zw).rgb;A=mix(A,mix(K,F,smoothstep(-.14,.10,vS2.x))*mix(.92,.80,uLin),vS2.y);}
  if(uPrn>.5){vec2 p=(vB.xy-uPB.xy)/uPB.zw;vec4 q=texture2D(uTopP,p);if(pt<.5&&vBN.z>.05&&p.x>0.&&p.x<1.&&p.y>0.&&p.y<1.)A=mix(A,q.rgb,q.a*smoothstep(.05,.30,vBN.z));}
  float f=max(fw.x,fw.y);f=f<3.?f:3.;float pr=TP[int(kf+.5)],fd=1.-smoothstep(pr*.16,pr*.55,f);
  if(fd>0.){float e=max(.006,f*.6),h0=thr(cm,kf),hx=thr(cm+vec2(e,0.),kf),hy=thr(cm+vec2(0.,e),kf);qA=-vec2(hx-h0,hy-h0)/e*TA[int(kf+.5)]*fd;float va=kf>2.5&&kf<4.5?.42:kf>.5&&kf<1.5?.34:kf>7.5&&kf<8.5?.45:.16;A*=1.+(h0-.55)*va*fd;}
  // worn denim: lighter where it rubs
  if(uWr>0.){float l=dot(A,vec3(.3,.59,.11));vec3 W=mix(A,vec3(l),.35)*2.1+.05;float w=smoothstep(.35,1.,D.a)*N2(cm*1.9)*.8+smoothstep(.6,.95,N2(cm*vec2(3.1,.9)))*.10;w+=exp(-pow((vB.y-.70)/.13,2.))*smoothstep(-.02,.09,vB.z)*.55*uTk*.111*(.6+.6*N2(cm*.55))+exp(-pow((vB.y-.47)/.07,2.))*smoothstep(0.,.08,vB.z)*.30*uTk*.111;A=mix(A,W,clamp(w*uWr,0.,.8));}
  // stitches
  float lw=.034+f*.35,ln=(1.-smoothstep(lw,lw+max(.02,f*.8),dl))*step(.02,D.a);if(ln>0.){vec2 g=dg,cx=cdx,cy=cdy;float dt=cx.x*cy.y-cx.y*cy.x;vec2 gu=vec2(g.x*cy.y-g.y*cx.y,g.y*cx.x-g.x*cy.x)/(abs(dt)+1e-7);float s=abs(gu.x)>abs(gu.y)?cm.y:cm.x;float ds=mix(.72,smoothstep(.0,.12,abs(fract(s/.30)-.5)-.10),1.-smoothstep(.05,.16,f));A=mix(A*(1.-.25*ln),uTh,ln*ds*min(1.,.08/max(f,.03)+.25));}
  if(back>.5){A*=.62;ao*=.62;ns*=.4;}
 }else if(pt<6.5){float x=cm.x-5.,y=cm.y-5.,hf=step(-.95,x)*step(x,-.9),xc=0.,a=abs(x),f=fy;float th=step(a,.24),sd=x>0.?.5:0.,tt=smoothstep(.10,.16,abs(fract(y/.27+sd)-.5));tt=mix(tt,.62,smoothstep(.06,.16,f));float mt=th*tt;A=mix(uZt*(.85+.15*sin(cm.x*60.)),pc.rgb,mt);ro=mix(.85,pm.y,mt);sp=mix(.03,pm.w,mt);sh=.2*(1.-mt);if(mt<.5&&a<.24)A*=.45;ao=1.;D.rg=vec2(.5);qA=vec2((x>0.?1.:-1.)*smoothstep(.05,.24,a)*mt*.5,0.);
 }else if(pt<7.5){vec2 p=cm-5.;float r=length(p);A=pc.rgb;if(pm.w<.2){float ho=1.;vec2 q=abs(p)-.24;ho=smoothstep(.07,.13,length(q));A*=mix(.12,1.,ho);A*=1.-.25*smoothstep(.55,.62,r)*smoothstep(.75,.68,r);}else A*=.75+.35*smoothstep(.62,.55,r)-.25*smoothstep(.55,.62,r)*smoothstep(.75,.68,r);ao=1.;D.rg=vec2(.5);
 }else{A=pc.rgb*(.80+.2*sin(cm.y*22.+(cm.x-5.)*10.));ao=1.;D.rg=vec2(.5);}
#elif KIND==4
 float pm=D.a,nl_=smoothstep(.66,.78,pm),pl=smoothstep(.03,.42,pm)*(1.-smoothstep(.58,.66,pm));sk=1.;A=uTone*uSk;float lt=dot(A,vec3(.3,.59,.11));
 A=mix(A,mix(A*vec3(1.12,.92,.88),pow(max(A,vec3(.001)),vec3(.60,.66,.72))*vec3(.86,.70,.62),smoothstep(.30,.04,lt)),pl*.85);A*=.95+.10*N2(vB.xy*46.+vB.z*30.);A*=mix(.72,1.06,smoothstep(.35,.95,D.b));
 vec3 Nc=uNail.r>=0.?uNail:mix(A*vec3(1.10,.96,.96),vec3(.72,.46,.40),.34);A=mix(A,Nc,nl_);ro=mix(.56,.20,nl_);sp=mix(.028,.045,nl_);sh=0.;ao=clamp(vCv,0.,1.)*mix(1.,smoothstep(.2,.8,D.b),.5);ns=1.;
#elif KIND==5
 {vec2 su=clamp(vUv,.003,.997),sc=vec2(1./3.,.5);D.r=texture2D(uDat,su*sc).r;D.g=texture2D(uDat,(su+vec2(1.,0.))*sc).r;float o5=texture2D(uDat,(su+vec2(2.,0.))*sc).r;vec3 m=smoothstep(vec3(.28),vec3(.72),vec3(texture2D(uDat,(su+vec2(0.,1.))*sc).r,texture2D(uDat,(su+vec2(1.,1.))*sc).r,texture2D(uDat,(su+vec2(2.,1.))*sc).r)),n=1.-m;
 float w[8]=float[8](n.x*n.y*n.z,m.x*n.y*n.z,n.x*m.y*n.z,n.x*n.y*m.z,m.x*m.y*n.z,m.x*n.y*m.z,n.x*m.y*m.z,m.x*m.y*m.z);vec4 c=vec4(0.);vec3 r=vec3(0.);for(int i=0;i<8;i++){c+=uSC[i]*w[i];r+=uSR[i]*w[i];}A=c.rgb;ro=r.x;sh=r.y;sp=.03+r.z;ao=mix(.10,1.,o5);ns=1.;A*=mix(.78,1.,o5);if(!gl_FrontFacing){A*=.4;ao*=.4;}}
#else
 al=C.a;if(al<CUT)discard;hr=1.;D=vec4(.5,.5,.2,1.);ao=mix(.75,1.,smoothstep(-.4,.6,Ng.y));if(uHairC.r>=0.)A=uHairC*clamp(dot(A,vec3(.3,.59,.11))/max(.004,uSkL),.15,3.2);ro=.6;sp=.045;sh=0.;
#endif
 // fine relief from the scan
 vec3 N=Ng;
#if KIND<2||KIND>=3
 {vec2 q=(D.rg*2.-1.)*ns;
#if KIND==3
 q=clamp(q+qA,-.93,.93);
#endif
vec3 dx=dFdx(vW),dy=dFdy(vW);vec2 ux=dFdx(vUv),uy=dFdy(vUv);vec3 r1=cross(dy,Ng),r2=cross(Ng,dx);vec3 Tt=r1*ux.x+r2*uy.x,Bt=r1*ux.y+r2*uy.y;float im=inversesqrt(max(max(dot(Tt,Tt),dot(Bt,Bt)),1e-20));N=normalize(Tt*im*q.x-Bt*im*q.y*-1.*uFin+Ng*sqrt(max(.05,1.-dot(q,q))));}
#if KIND<2
 {float f=max(length(dFdx(vUv)),length(dFdy(vUv)));float fade=smoothstep(.0011,.0003,f);if(fade>0.){vec2 g=vUv*mix(900.,520.,sk);float n0=N2(g),nx=N2(g+vec2(.35,0.))-n0,ny=N2(g+vec2(0.,.35))-n0;N=normalize(N+(dFdx(vW)*0.+cross(Ng,vec3(0.,1.,0.)))*nx*.35*fade*(1.-ey)+vec3(0.,1.,0.)*ny*.35*fade*(1.-ey));}}
#endif
#endif
 {float nn=dot(N,N);N=nn>.3&&nn<3.?N:Ng;}
 if(uMan>.5){vec3 A0=A;A=vec3(.86,.84,.82);sk=0.;hr=0.;ey=0.;ro=.32;sp=.05;sh=0.;N=normalize(mix(N,Ng,.75));
#if KIND==0
 if(max(max(t,b),s)>.5&&uMan<1.5){A=A0;ro=.8;sh=.3;N=Ng;}
#endif
 }
 vec3 E=normalize(cameraPosition-vW);float nl=dot(N,uL),nv=clamp(dot(N,E),.02,1.);vec3 H=normalize(uL+E);float nh=clamp(dot(N,H),0.,1.),vh=clamp(dot(E,H),0.,1.),S=shade(vW+Ng*.014,1.);
 vec3 wr=vec3(.46,.20,.10)*sk+vec3(.35)*hr,df=clamp((vec3(nl)+wr)/(1.+wr),0.,1.);df=mix(df,df*df*.35+df*.65,sk*.6);vec3 Sc=mix(vec3(S),pow(vec3(S),vec3(.42,.8,1.)),sk);
 vec3 aoc=pow(vec3(ao),mix(vec3(1.),vec3(.50,.85,1.05),sk));
 vec3 I0=irr(mix(N,Ng,sk*.45)),L1=uLC*df*Sc+I0*aoc;
 float s1=max(0.,dot(N,normalize(vec3(-.95,.12,-.05)))),s2=max(0.,dot(N,normalize(vec3(.95,.12,-.05))));vec3 side=(uC1*s1*s1+uC2*s2*s2)*ao;L1+=side;
 if(uFi.a>0.){float fk=.45+1.1*N2(vec2(vW.x*3.4+uT*1.3,vW.y*2.4-uT*3.6)),fr=pow(1.-nv,1.7)*1.7+max(0.,-N.y)*.45+.07;L1+=uFi.rgb*fr*fk*mix(1.25,.75,smoothstep(0.,1.6,vP.y))*mix(.6,1.,ao);}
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
 if(uLin<.5)col=tone(col);
 if(uDim<1.)col=mix(uRim.rgb*uRim.a*.45*pow(fc,1.6),col,uDim);
 if(uHolo>0.){float l=dot(col,vec3(.3,.59,.11)),ln=.78+.22*sin(vP.y*330.-uT*10.),fl=.92+.08*step(.12,fract(uT*3.7));vec3 h=mix(uDisC,vec3(1.),.18+l*.45+pow(fc,1.6)*.45)*(.80+l*.35)*mix(1.,ln,.5)*fl;h=mix(h,col,.18);col=mix(col,h,uHolo);al*=mix(1.,clamp(.62+.4*pow(fc,1.1)+.12*(ln-1.),0.,1.),uHolo);}
 al=min(al,1.);col=clamp(col,0.,64.);gl_FragColor=vec4(col*al,al)*uFade;}`;
const DV=`#include <skinning_pars_vertex>
#ifdef CLOTH
attribute vec2 aPP;uniform highp sampler2D uDsp;uniform float uDw;vec3 dsp(float i){int k=int(i+.5);return texelFetch(uDsp,ivec2(k&63,k>>6),0).xyz;}
#endif
void main(){vec3 transformed=position;
#include <skinbase_vertex>
#include <skinning_vertex>
vec4 w=modelMatrix*vec4(transformed,1.);
#ifdef CLOTH
if(uDw>.5)w.xyz+=(dsp(aPP.x)+dsp(aPP.y))*.5;
#endif
gl_Position=projectionMatrix*viewMatrix*w;}`;

// files
const got={},need=f=>got[f]??=new Promise((ok,no)=>{const e=document.createElement('script');e.src='people/'+f+'.js';e.onload=()=>{e.remove();ok()};e.onerror=()=>{delete got[f];e.remove();no(Error('file '+f))};document.head.append(e)});
const open=async(f,fl)=>{await need(fl||f);const b=atob(PACK[f]),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);const u=await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer(),n=new Uint32Array(u,0,1)[0],head=JSON.parse(new TextDecoder().decode(new Uint8Array(u,4,n)));let o=4+n;return{head,take:(K,c)=>{const r=new K(u,o,c);o+=r.byteLength;o+=(4-o%4)%4;return r}}};
// a picture goes to the graphics chip and is then thrown out of normal memory at once
const tex=async(f,o={})=>{let b,im;const bo={premultiplyAlpha:'none',colorSpaceConversion:'none',...(o.size?{resizeWidth:o.size,resizeHeight:o.size,resizeQuality:'high'}:{})};if(typeof f!='string'){try{b=await createImageBitmap(f,bo)}catch{f=await new Promise(r=>{const q=new FileReader;q.onload=()=>r(q.result);q.readAsDataURL(f)})}}else if(noFetch<2)try{const r=await fetch(f);if(!r.ok)throw 0;b=await createImageBitmap(await r.blob(),bo)}catch{b=null;noFetch++}
 if(!b){im=new Image;im.decoding='async';im.src=f;try{await im.decode()}catch{throw Error('picture '+f)}b=im;try{b=await createImageBitmap(im,bo)}catch{}}
 const t=new T.Texture(b);t.flipY=false;t.colorSpace=o.srgb?T.SRGBColorSpace:T.NoColorSpace;if(o.red)t.format=T.RedFormat;t.anisotropy=o.an??4;t.minFilter=T.LinearMipmapLinearFilter;if(o.wrap)t.wrapS=T.RepeatWrapping;t.onUpdate=()=>{t.onUpdate=null;b.close?.();if(im)im.src=''};t.needsUpdate=true;return t};
let noFetch=0;
const blank=()=>{const t=new T.DataTexture(new Uint8Array([200,200,200,255]),1,1);t.needsUpdate=true;return t};
const img=(c,o={})=>{const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=o.clamp?T.ClampToEdgeWrapping:o.mir?T.MirroredRepeatWrapping:T.RepeatWrapping;t.anisotropy=4;return t};
// recorded human movements. the first file has what everybody needs, the second one comes a little later with the rest
const unz=async f=>{await need(f);const b=atob(PACK[f]),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);delete PACK[f];return new Uint8Array(await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer())};
const readM=(u)=>{const n=new DataView(u.buffer).getUint32(0,true),head=JSON.parse(new TextDecoder().decode(u.subarray(4,4+n))),nb=head.n.length;let o=4+n;const dec=(f,ch)=>{const N=f*ch,a=new Int16Array(N);for(let c=0;c<ch;c++){let v=0;for(let i=0;i<f;i++){const k=c*f+i;v+=(u[o+k]|u[o+N+k]<<8)<<16>>16;a[i*ch+c]=v}}o+=N*2;return a},c={};for(const[k,[,f,d,sp,ev]]of Object.entries(head.c)){const Q=dec(f,nb*3),P=dec(f,3),t=Float32Array.from({length:f},(_,i)=>i*d/Math.max(1,f-1));c[k]={d,sp,ev,t,p:Float32Array.from(P,v=>v/1e4),q:head.n.map((_,b)=>{const r=new Float32Array(f*4);for(let i=0;i<f;i++){const x=Q[(i*nb+b)*3]/head.q,y=Q[(i*nb+b)*3+1]/head.q,z=Q[(i*nb+b)*3+2]/head.q,w=Math.sqrt(Math.max(0,1-x*x-y*y-z*z)),e=i*4,g=i&&r[e-4]*x+r[e-3]*y+r[e-2]*z+r[e-1]*w<0?-1:1;r[e]=x*g;r[e+1]=y*g;r[e+2]=z*g;r[e+3]=w*g}return r})}}return{n:head.n,hip:head.hip,c}};
const moveC={},moves=g=>moveC[g]??=(async()=>{const m=readM(await unz(g));setTimeout(()=>unz(g+'2').then(u=>{Object.assign(m.c,readM(u).c);m.all=1}).catch(()=>0),lite?6e3:2600);unz(g+'3').then(u=>{Object.assign(m.c,readM(u).c);m.live=1}).catch(()=>0);return m})();
// more movements, only when somebody uses them: jumps, dances, two people together. every body gets them at its own height
const moreJ={},more=f=>moreJ[f]??=more1(f).catch(e=>{delete moreJ[f];throw e}),more1=async f=>{const u=await unz(f);for(const g of['m','f']){const m=await moves(g);if(m['x_'+f])continue;m['x_'+f]=1;const r=readM(u),k=m.hip/r.hip;for(const c in r.c){const x=r.c[c];for(let i=0;i<x.p.length;i++)x.p[i]*=k;m.c[c]=x}}};
// dances: our own of every year (made to fit men and women), and the ones that were recorded
const dancesJ={},dances=(k=1)=>dancesJ[k]??=(k==2?more('d2'):Promise.all(['f','m'].map(async g=>{const m=await moves(g);Object.assign(m.c,readM(await unz('d1'+g)).c)}))).catch(e=>{delete dancesJ[k];throw e});
const LOOP1=/^walk|^strut|^stroll|^loop_|^v_/,IDLES=['idle','breathe','idle2','wait','wait2'],SPICE=['look','shake','hairt','stretch'];
const lin=h=>{const c=new T.Color(h);return[c.r,c.g,c.b]};
let place=null;const G={uSH:{value:Array.from({length:9},()=>V(0,0,0))},uEnv:{value:null},uL:{value:V(.5,.7,.6).normalize()},uLC:{value:new T.Color(2,2,2)},uExp:{value:1},uSh:{value:null},uSM:{value:new T.Matrix4()},uShR:{value:.006},uC1:{value:new T.Color(0,0,0)},uC2:{value:new T.Color(0,0,0)},uMir:{value:0},uIrr:{value:null},uLin:{value:0},uFi:{value:new T.Vector4()}};
const depthM=q=>new T.ShaderMaterial({vertexShader:DV,fragmentShader:'void main(){gl_FragColor=vec4(1.);}',side:T.DoubleSide,...(q?{defines:{CLOTH:1},uniforms:{uDsp:q.uDsp,uDw:q.uDw}}:{})});

const MOOD={hip:.5,shift:.35,power:.3,arms:.2,pocket:.4,couture:.15,mod:.3,stride:.25,vogue:.1,back:.45,collar:.35,hair:.6,hero:0,slouch:0,open:.5,think:.1,up:1,bow:.9,laugh:1.15,dust:.45,nails:.4,say:.55,groove:.75,sit:.4};
const seatM=()=>{const w=.23,h=.5,d=.23,r=.045,g=new T.BoxGeometry(2*w,h,2*d,10,14,10),a=g.attributes.position,n=g.attributes.normal,q=V(0,0,0),c=V(0,0,0);for(let i=0;i<a.count;i++){q.fromBufferAttribute(a,i);c.set(cl(q.x,-w+r,w-r),cl(q.y,-h/2+.012,h/2-r),cl(q.z,-d+r,d-r));q.sub(c);if(q.lengthSq()>1e-9)q.normalize();n.setXYZ(i,q.x,q.y,q.z);q.multiplyScalar(r).add(c);a.setXYZ(i,q.x,q.y+h/2,q.z)}
 const m=new T.ShaderMaterial({uniforms:{uL:G.uL,uLC:G.uLC,uExp:G.uExp,k:{value:1},c:{value:V(1,.30,.62)}},vertexShader:'varying vec3 n,p;void main(){n=normalize(mat3(modelMatrix)*normal);p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 n,p;uniform vec3 uL,uLC,c;uniform float uExp,k;void main(){vec3 N=normalize(n);float d=max(0.,dot(N,normalize(uL))),up=.5+.5*N.y;vec3 o=vec3(.62,.60,.66)*(.16+.30*up+.34*d*min(vec3(1.4),uLC*.7));o*=.80+.20*smoothstep(.0,.25,p.y);float l=smoothstep(.030,.022,abs(p.y-.035));o+=c*l*1.6;o=mix(o,pow(max(o,0.),vec3(.4545)),1.-k);gl_FragColor=vec4(o*mix(1.,1.,k),1.);}'}),x=new T.Mesh(g,m);x.position.z=-.035;x.frustumCulled=false;x.onBeforeRender=()=>{m.uniforms.k.value=filmed()?1:0};return x};
const people={},smT={};let made=0;
const load=(id,copy='')=>{const key=id+copy;let p=people[key];if(!p){p=people[key]={key,id,used:performance.now(),job:null,P:null};p.job=make(id,key).then(q=>{if(people[key]!=p){q.free();throw Error('gone')}p.P=q;return q}).catch(e=>{if(people[key]==p)delete people[key];throw e})}p.used=performance.now();return p.job};
// only this many people stay in memory. everyone else is given back completely
let MAX=3;const maxP=n=>{MAX=n;trim()};const trim=()=>{const l=Object.values(people).filter(p=>p.P&&!cast.includes(p.P)&&!p.P.pin).sort((a,b)=>b.used-a.used),n=cast.length;for(const p of l.slice(Math.max(0,MAX-n))){delete people[p.key];p.P.free()}};
const make=async(id,key)=>{init();const M=META[id];made++;const[{head:h,take},mv]=await Promise.all([open(String(id)),moves(M.g)]);delete PACK[id];delete got[id];let sI=window.SMT?.[id];if(!sI){await need(String(id));sI=window.SMT?.[id]||{};delete PACK[id];delete got[id]}clearTimeout(smT[id]);smT[id]=setTimeout(()=>{if(window.SMT)delete SMT[id]},2e4);const SP=k=>{const v=sI[k];return v?new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:'image/webp'}):`people/${id}_${k}.webp`};
 const[hd,hn,hm,hr,SKN]=await Promise.all([tex(`people/${id}_h.webp`,{srgb:1}),tex(SP('i1'),{red:1}),tex(SP('a'),{red:1}),M.o?tex(`people/${id}_o.webp`,{srgb:1,size:512}):null,GARM.get(M.g+'_skin')]),mk=blank(),b=null,n=null;
 const pos=Float32Array.from(take(Int16Array,h.v*3),v=>v/15e3),n8=take(Int8Array,h.v*4),nor=new Float32Array(h.v*3),aL=new Float32Array(h.v*3);for(let i=0;i<h.v;i++){for(let j=0;j<3;j++)nor[i*3+j]=n8[i*4+j]/127;aL[i*3+2]=n8[i*4+3]/127}
 const g=new T.BufferGeometry(),at=(k,a,s,z)=>g.setAttribute(k,new T.BufferAttribute(a,s,z)),uv=take(Uint16Array,h.v*2),si=take(Uint8Array,h.v*4),sw=take(Uint8Array,h.v*4);at('position',pos.slice(),3);at('normal',nor,3);at('uv',uv,2,true);at('skinIndex',si,4);at('skinWeight',sw,4,true);at('suv',new Float32Array(h.v*4),4);at('sfw',new Float32Array(h.v*2),2);at('sv2',new Float32Array(h.v*4),4);at('sg2',new Float32Array(h.v*2),2);at('aL',aL,3);g.setIndex(new T.BufferAttribute(take(Uint16Array,h.i),1));
 const dn=nor.slice(),wd={};for(let i=0;i<h.v;i++){const k=Math.round(pos[i*3]*2e3)+','+Math.round(pos[i*3+1]*2e3)+','+Math.round(pos[i*3+2]*2e3);(wd[k]??=[]).push(i)}for(const k in wd){const l=wd[k];if(l.length<2)continue;let a=0,b2=0,c=0;for(const i of l){a+=nor[i*3];b2+=nor[i*3+1];c+=nor[i*3+2]}const m=Math.hypot(a,b2,c)||1;for(const i of l){dn[i*3]=a/m;dn[i*3+1]=b2/m;dn[i*3+2]=c/m}}
 const root=new T.Group(),man=new T.Group(),bones=h.b.map((q,i)=>{const o=new T.Bone();o.name='b'+i;o.position.set(q[1],q[2],q[3]);o.quaternion.set(q[4],q[5],q[6],q[7]);return o});h.b.forEach((q,i)=>q[0]>=0?bones[q[0]].add(bones[i]):man.add(bones[i]));root.add(man);man.updateMatrixWorld(true);const sk=new T.Skeleton(bones),ix=Object.fromEntries(h.n.map((x,i)=>[x,i])),RM=sk.boneInverses.map(m=>m.clone().invert()),bp=x=>new T.Vector3().setFromMatrixPosition(RM[ix[x]]),BP=x=>bp(x).toArray();
 // where every point is along an arm or a leg: 0 shoulder or hip, .5 elbow or knee, 1 wrist or ankle
 {const kd=h.n.map(x=>/UpperArm|Forearm|ForeTwist|UpArmTwist|Hand|Finger/.test(x)?1:/Thigh|Calf|Foot|Toe/.test(x)?2:0),sd=h.n.map(x=>x[0]=='L'?'L':'R'),seg={};for(const s of['L','R']){seg[s+1]=[bp(s+' UpperArm'),bp(s+' Forearm'),bp(s+' Hand')];seg[s+2]=[bp(s+' Thigh'),bp(s+' Calf'),bp(s+' Foot')]}const p=V(0,0,0),d=V(0,0,0),a=V(0,0,0);for(let i=0;i<h.v;i++){const j=si[i*4],k=kd[j];aL[i*3+1]=k;if(!k)continue;const[A,B,C]=seg[sd[j]+k];p.fromArray(pos,i*3);let best=9,s=0;for(const[P0,P1,o]of[[A,B,0],[B,C,.5]]){d.subVectors(P1,P0);const L=d.lengthSq(),t=cl(a.subVectors(p,P0).dot(d)/L,o?0:-.4,o?1.8:1),q=a.copy(P0).addScaledVector(d,t).distanceTo(p);if(q<best){best=q;s=o+t*.5}}aL[i*3]=s}}
 const v3=(...a)=>({value:V(...a)}),v4=(...a)=>({value:new T.Vector4(...a)}),v1=x=>({value:x}),co=a=>({value:new T.Color(...a)});
 const u={uGl:v1(0),uT:v1(0),uHeat:v1(0),uDim:v1(1),uCut:v1(-99),uHolo:v1(0),uFade:v1(1),uBed:v1(0),uMan:v1(0),uFin:v1(1),uNS:v1(1),uDis:{value:new T.Vector2(3,0)},uScan:{value:new T.Vector2(0,0)},uDisC:co([1,1,1]),uSk:co([1,1,1]),uRim:v4(1,1,1,0),uMask:v1(mk),uTop:v1(blank()),uBot:v1(blank()),uTopP:v1(blank()),uBotP:v1(blank()),uFr:v1(blank()),uBk:v1(blank()),uFr2:v1(blank()),uBk2:v1(blank()),uCl2:v1(0),uTB:v4(-.13,1.02,.26,.34),uBB:v4(0,0,1,1),uCl:v4(0,0,0,0),uRo:v4(.86,.86,.3,.3),uTS:{value:new T.Vector2(4.4,4.4)},uShoe:co([-1,0,0]),uFace:v1(blank()),uFOn:v1(0),uFM:v1(new T.Matrix3()),uFG:co([1,1,1]),uTone:co(M.tone),uAvT:co(M.top),uAvB:co(M.bot),uSkL:v1(M.hl),uHairC:co([-1,0,0]),uEyeC:co([-1,0,0]),uLen:v4(-1,-1,0,0),...G};
 const geos=[],mats=[],dep=depthM(),add=(k,own,o={},ord=0)=>{const q=h.g.find(x=>x[0]==k);if(!q)return;const e=new T.BufferGeometry();for(const a in g.attributes)e.setAttribute(a,g.attributes[a]);e.setIndex(g.index);e.setDrawRange(q[1],q[2]);const m=new T.ShaderMaterial({vertexShader:PV,fragmentShader:PF,uniforms:{...u,...own},defines:{KIND:o.kind,CUT:o.cut||'.5'},side:o.kind==2?T.DoubleSide:T.FrontSide,transparent:!!o.tr,depthWrite:!o.tr,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.OneFactor,blendDstAlpha:T.OneMinusSrcAlphaFactor}),x=new T.SkinnedMesh(e,m);x.bind(sk,new T.Matrix4());x.frustumCulled=false;x.renderOrder=ord;x.dep=dep;x.solid=!o.tr;man.add(x);geos.push(e);mats.push(m);return x};
 const bm=add('head',{uMap:v1(hd),uDat:v1(hn),uMask:v1(hm)},{kind:1});
 const W3=await GARM.dresser({id,M,h,man,sk,ix,u,G,PV,PF,CB:mats[0],depthM,pos,g,geos,mats,bp,SKN,blank});if(hr){add('opacity',{uMap:v1(hr),uDat:v1(blank())},{kind:2,cut:'.62'});add('opacity',{uMap:v1(hr),uDat:v1(blank())},{kind:2,cut:'.02',tr:1},2)}
 for(const t of[hd,hn,hm,hr])if(t){R.initTexture(t);await new Promise(r=>setTimeout(r,0))}
 const mx=new T.AnimationMixer(man),k=h.hip/mv.hip,act={},clip=c=>act[c]??=(()=>{const q=mv.c[c];if(!q)return act.idle;const tr=mv.n.map((x,i)=>x in ix?new T.QuaternionKeyframeTrack(`b${ix[x]}.quaternion`,q.t,q.q[i]):0).filter(Boolean);tr.push(new T.VectorKeyframeTrack(`b${ix.Pelvis}.position`,q.t,Float32Array.from(q.p,v=>v*k)));const a=mx.clipAction(new T.AnimationClip(c,q.d,tr));a.setLoop(LOOP1.test(c)||c=='crouch'||c=='clap'?T.LoopRepeat:c=='spread'?T.LoopPingPong:T.LoopOnce,Infinity);a._n=c;a._d=q.d;a.clampWhenFinished=true;return a})();
 let cur=null,rim=0;const swap=(q,t)=>{const o=u[q].value;if(o&&o!=t&&!o._keep)o.dispose();u[q].value=t};
 // the face: eyelids close, eyes look around, the mouth moves when talking
 const F={t:Math.random()*3,bl:0,nx:1+Math.random()*3,gx:0,gy:0,tx:0,ty:0,gt:0,talk:0,jaw:0,sm:.25,sleep:0},rest={},qh=new T.Quaternion,qa=new T.Quaternion,qb=new T.Quaternion,va=V(0,0,0),vb=V(0,0,0);
 const face=(n,ax,an,piv,dx=0,dy=0,dz=0)=>{const i=ix[n];if(i==null)return;const o=bones[i],r=rest[n]??=(()=>{const pi=h.b[i][0],pm=RM[pi],pq=new T.Quaternion,pp=V(0,0,0);pm.decompose(pp,pq,V(0,0,0));const wp=V(0,0,0),wq=new T.Quaternion;RM[i].decompose(wp,wq,V(0,0,0));return{pp,iq:pq.clone().invert(),wp,wq}})();qa.setFromAxisAngle(va.set(...ax),an);vb.copy(r.wp);if(piv)vb.sub(piv).applyQuaternion(qa).add(piv);vb.x+=dx;vb.y+=dy;vb.z+=dz;o.position.copy(vb.sub(r.pp).applyQuaternion(r.iq));o.quaternion.copy(r.iq).multiply(qb.copy(qa).multiply(r.wq))};
 const eL=bp('L Eye'.replace(' ','')),eR=bp('REye'),jw=bp('MJaw');
 const alive=dt=>{F.t+=dt;if(F.sleep)F.bl=1;else{if(F.t>F.nx){F.nx=F.t+(Math.random()<.18?.22:2+Math.random()*4);F.b0=F.t}const q=F.t-(F.b0??-9);F.bl=q<.07?q/.07:q<.10?1:q<.24?1-(q-.10)/.14:0}if(F.t>F.gt){F.gt=F.t+.7+Math.random()*2.4;const f=Math.random()<.62;F.tx=f?0:(Math.random()-.5)*.5;F.ty=f?0:(Math.random()-.5)*.22}F.gx+=(F.tx-F.gx)*Math.min(1,dt*26);F.gy+=(F.ty-F.gy)*Math.min(1,dt*26);
  const X=[1,0,0],a=.52*Math.max(F.bl,.15+F.sm*.08)+F.gy*-.25;for(const[s,e]of[['L',eL],['R',eR]]){face(s+'EyeBlinkTop',X,a,e);face(s+'EyeBlinkBottom',X,-.12*F.bl-F.sm*.05,e);const i=ix[s+'Eye'],o=bones[i];o.quaternion.copy(rest['e'+s]??=o.quaternion.clone());qa.setFromAxisAngle(va.set(0,1,0),F.gx*.35+(F.ex||0));qb.setFromAxisAngle(va.set(1,0,0),F.gy*.4-(F.ey||0));const pm=RM[h.b[i][0]],pq=rest['q'+s]??=new T.Quaternion().setFromRotationMatrix(pm);qh.copy(pq).invert().multiply(qa.multiply(qb)).multiply(pq);o.quaternion.premultiply(qh)}
  const tk=F.talk?cl(.45+.55*Math.sin(F.t*21)+.4*Math.sin(F.t*34.7+1)+.3*Math.sin(F.t*9.1),0,1.2):0;const lq=F.lol?cl(Math.sin(F.t*.83)*1.7+.2,0,1)*(.55+.55*Math.sin(F.t*24)):F.say?cl(Math.sin(F.t*.7+1)*3,0,1)*cl(.35+.5*Math.sin(F.t*19)+.35*Math.sin(F.t*31+1),0,1)*.8:0;F.jaw+=(Math.max(tk*F.talk,lq)-F.jaw)*Math.min(1,dt*22);const j=F.jaw*.075;face('MJaw',X,j,jw);const S=F.sm;for(const[s,d]of[['L',1],['R',-1]]){face(s+'MouthCorner',X,j*.5,jw,d*(.0042*S-.0014*F.jaw),.0034*S,-.001*S);face(s+'Cheek',X,0,null,d*.0010*S,.0028*S,.0012*S);face(s+'MouthBottom',X,j,jw);face(s+'OuterEyebrow',X,0,null,0,.0012*(P.brow||0),0);face(s+'InnerEyebrow',X,0,null,0,.0020*(P.brow||0),0)}face('MBottomLip',X,j,jw);face('MTongue',X,j*.8,jw)};
 // poses: hands and feet are pulled to where the pose wants them, the rest of the body follows
 const gp=(o,v)=>v.setFromMatrixPosition(o.matrixWorld),A3=[V(0,0,0),V(0,0,0),V(0,0,0),V(0,0,0),V(0,0,0),V(0,0,0),V(0,0,0)],turnW=(o,q)=>{o.parent.getWorldQuaternion(qh);qa.copy(qh).invert().multiply(q).multiply(qh);o.quaternion.premultiply(qa);o.updateMatrixWorld(true)};
 const limb=(a,b,c,tg,pole,w)=>{const A=bones[ix[a]],B=bones[ix[b]],D=bones[ix[c]],[p0,p1,p2,d,e,n,x]=A3;gp(A,p0);gp(B,p1);gp(D,p2);const l1=p0.distanceTo(p1),l2=p1.distanceTo(p2);x.copy(p2).lerp(tg,w);d.subVectors(x,p0);const L=Math.min(d.length(),(l1+l2)*.998);d.normalize();const ca=cl((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1),sa=Math.sqrt(1-ca*ca);e.subVectors(p1,p0);e.addScaledVector(d,-e.dot(d)).normalize();n.copy(pole).addScaledVector(d,-pole.dot(d)).normalize();e.lerp(n,w).addScaledVector(d,-e.dot(d)).normalize();n.copy(p0).addScaledVector(d,ca*l1).addScaledVector(e,sa*l1);const q=new T.Quaternion().setFromUnitVectors(va.subVectors(p1,p0).normalize(),vb.subVectors(n,p0).normalize());turnW(A,q);gp(B,p1);gp(D,p2);e.copy(p0).addScaledVector(d,L);q.setFromUnitVectors(va.subVectors(p2,p1).normalize(),vb.subVectors(e,p1).normalize());turnW(B,q)};
 // a hand that holds on to something in the world: where, where the elbow points, how the hand lies (along x, palm towards y), and how much
 const gX=V(0,0,0),gY=V(0,0,0),gZ=V(0,0,0),gM=new T.Matrix4,gQ=new T.Quaternion,grip=(d,tg,pole,w,xd,yd,wh=w)=>{limb(d+' UpperArm',d+' Forearm',d+' Hand',tg,pole,w);if(!xd)return;const o=bones[ix[d+' Hand']];gX.copy(xd).normalize();gY.copy(yd).addScaledVector(gX,-yd.dot(gX)).normalize();gZ.crossVectors(gX,gY);gQ.setFromRotationMatrix(gM.makeBasis(gX,gY,gZ));o.getWorldQuaternion(qa);qa.slerp(gQ,wh);o.parent.getWorldQuaternion(qh);o.quaternion.copy(qh.invert().multiply(qa));o.updateMatrixWorld(true)},
 // fingers. every joint bends around its own axis, in degrees, the way a hand does it: first, second, last joint, and how far the finger is spread. first the thumb
 HA=(()=>{const o={};for(const d of['L','R']){const J=x=>bp(`${d} ${x}`),wr=J('Hand'),mc=[0,1,2,3,4].map(f=>J('Finger'+f)),up=V(0,0,0);for(let i=1;i<5;i++)up.add(mc[i]);up.multiplyScalar(.25).sub(wr).normalize();const ac=mc[1].clone().sub(mc[4]);ac.addScaledVector(up,-ac.dot(up)).normalize();const dr=new T.Vector3().crossVectors(up,ac);if(dr.dot(V(d=='L'?.75:-.75,.55,.1))<0)dr.negate();const pc=mc[3].clone().addScaledVector(dr,-.035),l=[];for(let f=0;f<5;f++){const p=['','1','2'].map(x=>J('Finger'+f+x));for(let j=0;j<3;j++){const i=ix[`${d} Finger${f}${['','1','2'][j]}`];if(i==null)continue;const e=(j<2?p[j+1].clone().sub(p[j]):p[2].clone().sub(p[1])).normalize(),ax=f?new T.Vector3().crossVectors(dr,e).normalize():new T.Vector3().crossVectors(e,pc.clone().sub(p[j]).normalize()).normalize(),sp=(f?dr:new T.Vector3().crossVectors(ax,e)).clone().normalize().multiplyScalar(d=='L'?1:-1),pq=new T.Quaternion,wq=new T.Quaternion;RM[h.b[i][0]].decompose(V(0,0,0),pq,V(0,0,0));RM[i].decompose(V(0,0,0),wq,V(0,0,0));l.push({b:bones[i],k:f*4+j,s:j?-1:f*4+3,ax,sp,iq:pq.invert(),wq})}}o[d]=l}return o})(),
 HX={relax:[10,12,16,6, 18,24,12,3, 24,30,15,0, 28,34,17,-2, 30,36,18,-5],soft:[8,8,10,4, 9,14,7,3, 17,23,11,0, 22,28,14,-1, 17,21,10,-4],fist:[34,40,48,16, 76,98,56,0, 80,100,58,0, 82,98,58,0, 80,94,56,0],flat:[2,4,6,0, 3,5,3,1, 3,5,3,0, 4,6,3,-1, 5,7,4,-2],open:[-14,-4,-4,-14, 0,4,2,9, 2,5,3,2, 3,6,4,-5, 2,5,3,-13],point:[30,38,34,12, 2,5,3,0, 66,88,48,0, 74,94,52,0, 76,92,52,0],peace:[36,46,42,16, 1,4,2,9, 1,4,2,-7, 74,96,54,0, 76,94,52,0],thumb:[-20,-10,-12,-10, 74,98,56,0, 78,100,58,0, 80,98,58,0, 78,94,56,0],hip:[-10,2,4,-12, 30,24,12,3, 34,28,14,0, 36,30,15,-2, 36,30,15,-6],pocket:[6,10,10,8, 20,18,9,2, 22,20,10,0, 24,22,11,-1, 26,24,12,-3],hold:[22,24,20,14, 40,46,24,3, 46,52,28,0, 50,56,30,-1, 50,56,30,-3],pinch:[26,30,26,12, 48,50,24,0, 34,40,20,0, 26,32,16,-2, 20,26,13,-5],show:[4,6,6,0, 14,12,6,4, 12,10,5,1, 12,10,5,-3, 14,12,6,-8],half:[20,24,24,10, 44,58,30,0, 50,64,34,0, 54,66,36,0, 54,64,34,-2]},
 hq1=new T.Quaternion,hq2=new T.Quaternion,finger=(o,a,sp,out)=>{hq1.setFromAxisAngle(o.ax,a/57.3);if(o.s>=0)hq1.premultiply(hq2.setFromAxisAngle(o.sp,sp/57.3));return out.copy(o.iq).multiply(hq1).multiply(o.wq)},
 // closes or flattens a hand from what it does now. w: how much
 curl=(d,w,flat=0)=>{const S=HX[flat?(flat>1.4?'hold':'flat'):'fist'];for(const o of HA[d])o.b.quaternion.slerp(finger(o,S[o.k],o.s>=0?S[o.s]:0,gQ),w)},
 // a point on the skin, found once in the standing pose and then carried by the bones: x to the left, y up, the back or the front
 skA={},onSkin=(x,y,back,out,n)=>{const k=x+'|'+y+back,i=skA[k]??=(()=>{let b=-1,z=back?1e9:-1e9;const Y=y*h.hip/.93;for(const r of[.03,.06,.12]){for(let i=0;i<h.v;i++){if(aL[i*3+1]||Math.abs(pos[i*3]-x)>r||Math.abs(pos[i*3+1]-Y)>r)continue;const q=pos[i*3+2];if(back?q<z:q>z){z=q;b=i}}if(b>=0)break}return Math.max(0,b)})();out.set(0,0,0);n?.set(0,0,0);for(let j=0;j<4;j++){const w=sw[i*4+j]/255;if(!w)continue;const b=si[i*4+j];gM.multiplyMatrices(bones[b].matrixWorld,sk.boneInverses[b]);gX.set(pos[i*3],pos[i*3+1],pos[i*3+2]).applyMatrix4(gM);out.addScaledVector(gX,w);if(n){gY.set(nor[i*3],nor[i*3+1],nor[i*3+2]).transformDirection(gM);n.addScaledVector(gY,w)}}n?.normalize();return out};
 // a soft cube to sit on, with a line of light around its foot
 let sit=null;const seat=on=>{if(!on){if(sit)sit.visible=false;return}if(!sit){sit=seatM();root.add(sit)}sit.visible=true};
 const P={grip,curl,hand:(d,x)=>{(P.hs??={})[d]=x||null},HX,onSkin,pd:V(0,0,0),ph:Math.random()*9,gz:{w:0,t:0,on:1,y:0,p:0},id,key,h,root,man,u,bones,sk,ix,mesh:bm,geo:g,pos,nor,dn,si,sw,uv,aL,BP,M,F,yaw:0,vel:0,base:0,speed:c=>mv.c[c].sp*k,dur:c=>mv.c[c].d,has:c=>c in mv.c,get ct(){return cur?cur.time:0},
  // standing around is never one movement: whole recordings follow each other, in a new order every time
  play(c,f=.35,at){if(P.dead)return P;const lv=c=='idle'&&P.rest&&mv.c[P.rest];if(c=='idle'&&P.now=='idle'&&!P._nx&&(lv?cur?._n==P.rest:!/^v_/.test(cur?._n)))return P;let k=c;if(lv){k=P.rest;at??=lv.ev?.s||0}else if(c=='idle'){const q=P._nx?IDLES.filter(x=>x in mv.c&&x!=cur?._n):['idle'];k=q[Math.floor(Math.random()*q.length)]||'idle';if(P._nx&&P.lively!==0&&Math.random()<.22){const w=SPICE.filter(x=>x in mv.c);if(w.length)k=w[Math.floor(Math.random()*w.length)]}if(!P._nx&&at==null)at=Math.random()*mv.c[k].d*.7}P._nx=0;const a=clip(k);if(cur==a&&!(at!=null&&!f)){P.now=c;return P}if(!f)mx.stopAllAction();a.reset();if(at!=null)a.time=at;a.enabled=true;a.setEffectiveTimeScale(1);a.setEffectiveWeight(1).play();if(cur&&f)a.crossFadeFrom(cur,f,false);else if(cur&&cur!=a)cur.stop();cur=a;P.now=c;return P},
  pace(s){cur?.setEffectiveTimeScale(s);return P},
  // pose data: see poses.js. w goes 0..1
  pose(o,f=.5){P.pf=f;P.want=o||null;if(o?.dn&&!('v_'+o.v in mv.c))dances(o.dn).catch(()=>0);if(o?.v)F.sm=MOOD[o.v]??(o.dn?.75:.3);F.lol=o?.v=='laugh'?1:0;F.say=o?.v=='say'?1:0;seat(o?.v=='sit');const v=o?.v?'v_'+o.v:null,ok=v&&v in mv.c;P.rest=ok?v:null;P.po=ok?null:o||null;if(P.po&&!P.pc)P.pc={w:0,s:{}};if(P.now=='idle'&&(ok||/^v_/.test(cur?._n))){if(ok&&P.pc&&f<.1)P.pc.w=0;P.play('idle',f<.05?0:Math.max(.25,f*1.3))}return P},
  update(dt){man.visible=!!W3.on;if(P.want?.v&&!P.rest&&('v_'+P.want.v)in mv.c)P.pose(P.want,.6);mx.update(dt);u.uT.value+=dt;if(P.auto!==0){rim*=Math.exp(-dt*3.2);u.uRim.value.w=rim+(P.base||0)}if(cur&&!LOOP1.test(cur._n)&&cur._n!='crouch'&&cur._n!='clap'&&cur._n!='spread'&&cur.time>=cur._d-.85){if(P.now=='idle'){P._nx=1;P.play('idle',.8)}else if(P.now!='win'||cur.time>=cur._d-.4){const o=P.then;P.then=null;P.now='';P._nx=1;P.play(o||'idle',.6)}}if(!P.held){P.yaw+=P.vel;P.vel*=Math.exp(-dt*3.4)}if(P.pc)bend(dt);hands(dt);gaze(dt);alive(dt)},
  flash(c,p){const q=new T.Color(c);u.uRim.value.set(q.r,q.g,q.b,rim=Math.min(3,rim*.6+p*.7))},
  rim(c,p){const q=new T.Color(c);P.base=p*.7;u.uRim.value.set(q.r,q.g,q.b,p*.7)},
  // a look: null keeps the clothes this person came in. pt = woven pattern, img = fabric cut from a photo, print = the picture on the front, len = sleeve and leg length
  look(L){P.L=L||{};P.ready=W3.wear(P.L);return P},
  // the body gets rounder or slimmer, the clothes go with it
  fitting(){const B=P.B||{},arr=g.attributes.position.array,w=B.w||0,ny=bp('Neck').y;arr.set(pos);if(w)for(let i=0;i<h.v;i++){if(aL[i*3+1])continue;const y=pos[i*3+1];let d=0;if(y>ny-.12)d=w*.004*Math.exp(-(((y-ny-.05)/.05)**2))+(y>ny+.06?w*.0028*Math.exp(-(((y-h.mo-.01)/.045)**2)):0);if(d){arr[i*3]+=dn[i*3]*d;arr[i*3+1]+=dn[i*3+1]*d*.35;arr[i*3+2]+=dn[i*3+2]*d}}if(P.W)P.W(arr);g.attributes.position.needsUpdate=true;W3.fit(B);P.tall=1+(B.y||0)*.06;man.scale.setScalar(P.tall)},
  shape(B){P.B=B;P.fitting();return P},
  // the cloth on the way: what is worn now, and everything that has to do with it
  W3,get worn(){return W3.on},
  skin(c){c?u.uSk.value.setRGB(...c):u.uSk.value.setRGB(1,1,1);return P},hair(c){c?u.uHairC.value.set(c):u.uHairC.value.setRGB(-1,0,0);return P},eyes(c){c?u.uEyeC.value.set(c):u.uEyeC.value.setRGB(-1,0,0);return P},
  get tone0(){return M.tone.map(v=>Math.pow(v,1/2.2)*255)},
  mask(f){if(!f){u.uFOn.value=0;P.skin(null);P.W=null;return}const x=new T.DataTexture(f.d,f.w,f.h);x.colorSpace=T.SRGBColorSpace;x.magFilter=x.minFilter=T.LinearFilter;x.needsUpdate=true;swap('uFace',x);const[a,b,w,h2]=f.box;u.uFM.value.set(1/w,0,-a/w,0,1/h2,-b/h2,0,0,1);u.uFG.value.setRGB(f.s,f.s,f.s);u.uFOn.value=2;P.skin(f.k)},
  at(b,o=V(0,0,0)){return bones[ix[b]].getWorldPosition(o)},
  // where the face points
  fwd(o=V(0,0,0)){bones[ix.Head].getWorldQuaternion(gQ);return o.set(0,0,1).applyQuaternion(hR0?gQ.multiply(hR0):gQ)},
  // the sharper pictures, only for the person you are looking at
  async sharp(){if(P.sh||lite||P.dead)return;P.sh=1;const n=++shN;try{for(const[f,k,un,o]of[['h2',1,'uMap',{srgb:1,an:8}],['i',1,'uDat',{red:1}]]){const t=await tex(`people/${id}_${f}.webp`,o);if(P.dead||!P.sh||n!=shN){t.dispose();return}R.initTexture(t);(P.big??=[]).push(t);for(const m of mats)if(m.defines.KIND==k)m.uniforms[un].value=t;await new Promise(r=>setTimeout(r,60))}}catch{}},
  soft(){P.sh=0;if(!P.big)return;for(const m of mats){const k=m.defines.KIND;if(k==1){m.uniforms.uMap.value=hd;m.uniforms.uDat.value=hn}}P.big.forEach(t=>t.dispose());P.big=null},
  clear(){Object.assign(P,{base:0,auto:1,yaw:0,vel:0,held:0,brow:0});Object.assign(F,{talk:0,sm:.25,sleep:0});rim=0;u.uGl.value=u.uHeat.value=u.uHolo.value=u.uMan.value=0;u.uFade.value=1;u.uCut.value=-99;u.uDis.value.set(3,0);u.uScan.value.y=0;u.uDim.value=1;u.uRim.value.w=0;root.visible=true;root.position.set(0,0,0);root.rotation.set(0,0,0);root.scale.setScalar(1);man.position.set(0,0,0);man.rotation.set(0,0,0);u.uBed.value=0;P.face0=null;P.gaze=1;P.look3=null;P.then=null;P.lively=1;P.want=P.rest=null;P.hs=null;F.lol=F.say=0;seat(0);if(P.pc){P.pc.w=0;P.po=null}return P},
  free(){P.dead=1;if(sit){sit.geometry.dispose();sit.material.dispose()}root.removeFromParent();mx.stopAllAction();mx.uncacheRoot(man);W3.free();geos.forEach(x=>x.dispose());g.dispose();mats.forEach(x=>x.dispose());dep.dispose();sk.dispose();P.big?.forEach(t=>t.dispose());for(const x of[b,n,hd,hn,mk,hm,hr])x?.dispose();for(const q in u){const t=u[q].value;if(t?.isTexture&&!(q in G)&&!t._keep)t.dispose()}for(const m of mats)m.uniforms.uDat.value?.dispose();P.pos=P.nor=P.dn=P.si=P.sw=P.uv=P.aL=null}};
 W3.P=P;
 // which shape a hand has right now: from the pose, from what the person does, or simply hanging
 const HP={hip:['hip','relax'],power:['hip','hip'],arms:['pocket','pocket'],pocket:['pocket','pocket'],couture:['hip','soft'],mod:['open','open'],stride:['half','half'],vogue:['soft','open'],back:['hip','soft'],collar:['pocket','pinch'],hair:['hip','soft'],hero:['fist','fist'],slouch:['relax','pocket'],open:['pinch','pinch'],think:['half','half'],up:['open','open'],bow:['relax','flat'],laugh:['relax','relax'],say:['show','show'],dust:['relax','flat'],nails:['relax','show'],groove:['half','half'],sit:['relax','relax']},rst=M.g=='f'?'soft':'relax',
 want=d=>{if(P.hs?.[d])return P.hs[d];const n=P.now||'';if(/clap/.test(n))return'flat';if(/wave|hello/.test(n))return'open';if(/win|cheer|jump/.test(n))return'half';if(/point/.test(n)&&d=='R')return'point';if(/run/.test(n))return'half';const v=n=='idle'&&P.want?.v&&HP[P.want.v];return v?v[d=='L'?0:1].replace('relax',rst):rst},
 HC={L:null,R:null},WR=['L Hand','R Hand'].map(x=>[bones[ix[x]],Math.random()*6.3]).filter(x=>x[0]),HN=Array.from({length:40},()=>Math.random()*6.3),hands=dt=>{const k=P.still?0:1,t=F.t;for(const d of['L','R']){const S=HX[want(d)]||HX.relax,c=HC[d]??=S.slice(),q=Math.min(1,dt*6.5);for(let i=0;i<20;i++)c[i]+=(S[i]-c[i])*q;const j=d=='L'?0:20;for(const o of HA[d]){const f=o.k>>2,n=k*((f?1:.6)*(1.9*Math.sin(t*(.55+f*.09)+HN[j+f])+1.1*Math.sin(t*1.7+HN[j+5+f])));finger(o,c[o.k]+n*((o.k&3)?.8:1),o.s>=0?c[o.s]+n*.3:0,o.b.quaternion)}}if(!k)return;for(const[o,ph]of WR){qa.setFromAxisAngle(va.set(0,.6,.8),.022*Math.sin(t*.9+ph)+.014*Math.sin(t*2.1+ph*2));o.quaternion.multiply(qa)}};
 const gf=V(0,0,0),gt=V(0,0,0),gh=V(0,0,0),hR0=RM[ix.Head]?new T.Quaternion().setFromRotationMatrix(RM[ix.Head]).invert():null;const gaze=dt=>{const g=P.gz;if(P.gaze===0||F.sleep||!hR0||!root.parent){F.ex=F.ey=0;return}g.t-=dt;if(g.t<0){g.on=Math.random()<.74?1:0;g.t=g.on?2.5+Math.random()*5:.8+Math.random()*1.8}root.updateMatrixWorld(true);const hb=bones[ix.Head];hb.getWorldQuaternion(qh);gf.set(0,0,1).applyQuaternion(qb.copy(qh).multiply(hR0));gp(hb,gh);gt.copy(P.look3||(view?.cam||C).position);gt.sub(gh);gt.y-=.08;const yw=(a)=>Math.atan2(a.x,a.z),pt=a=>Math.atan2(a.y,Math.hypot(a.x,a.z));let dy=yw(gt)-yw(gf);dy=((dy+Math.PI)%6.28319+6.28319)%6.28319-Math.PI;const dp=pt(gt)-pt(gf),ok=Math.abs(dy)<1.15?1:0,k=Math.min(1,dt*(g.on?4.2:2.6));g.w+=((g.on&&ok?1:0)-g.w)*k;const Y=cl(dy,-.75,.75)*.82*g.w,X=cl(dp,-.4,.4)*.75*g.w;g.y+=(Y-g.y)*Math.min(1,dt*7);g.p+=(X-g.p)*Math.min(1,dt*7);if(Math.abs(g.y)+Math.abs(g.p)>.002)for(const[n,m]of[['Neck',.38],['Head',.62]]){const o=bones[ix[n]];if(!o)continue;qa.setFromAxisAngle(va.set(0,1,0),g.y*m);const q=qa.clone();qa.setFromAxisAngle(va.set(Math.cos(yw(gt)),0,-Math.sin(yw(gt))),-g.p*m);turnW(o,q.multiply(qa))}F.ex=cl((dy-g.y)*g.w,-.5,.5);F.ey=cl((dp-g.p)*g.w,-.3,.3)};
 const bend=dt=>{const c=P.pc,o=P.po,sp=1-Math.exp(-dt*(7/Math.max(.15,P.pf*2)));c.w+=((o?1:0)-c.w)*sp;if(c.w<.004){if(!o)c.w=0;return}if(o)for(const k in o){const v=o[k];if(!Array.isArray(v))continue;const q=c.s[k];if(!q||c.w<.02)c.s[k]=v.slice();else for(let i=0;i<v.length;i++)q[i]+=(v[i]-q[i])*sp}const s=c.s,W=c.w,H=h.hip/.93,yw=root.rotation.y;root.updateMatrixWorld(true);const toW=(a,out)=>man.localToWorld(out.set(a[0]*H,a[1]*H,a[2]*H));const E=(n,a,k=1)=>{if(!a)return;const o2=bones[ix[n]];if(!o2)return;const q=new T.Quaternion().setFromEuler(new T.Euler(a[0]*W*k,a[1]*W*k,a[2]*W*k));man.getWorldQuaternion(qb);turnW(o2,qb.clone().multiply(q).multiply(qb.clone().invert()))};
   const pe=bones[ix.Pelvis];if(s.hip){pe.position.x+=s.hip[0]*W*H;pe.position.y+=s.hip[1]*W*H;pe.position.z+=s.hip[2]*W*H;pe.updateMatrixWorld(true)}const pd=P.pd;pd.x=(pe.position.x)*1;pd.y=pe.position.y-h.hip-(s.hip?.[1]||0)*W*H;pd.z=pe.position.z-(s.hip?.[2]||0)*W*H;pd.x-=(s.hip?.[0]||0)*W*H;const ns=(k,a)=>Math.sin(F.t*.37*k+P.ph*k)*a+Math.sin(F.t*.83*k+P.ph*3.1)*a*.45;E('Pelvis',s.pel);const sn=s.sp?[s.sp[0]+ns(1,.018),s.sp[1]+ns(.8,.035),s.sp[2]+ns(.6,.016)]:null,hn=s.hd?[s.hd[0]+ns(1.3,.03),s.hd[1]+ns(.7,.07),s.hd[2]+ns(1.1,.025)]:null;E('Spine1',sn,.5);E('Spine2',sn,.5);E('Head',hn);
   const pl=V(0,0,0),tg=V(0,0,0),dir=(a,o2)=>o2.set(a[0],a[1],a[2]).applyQuaternion(man.getWorldQuaternion(qb));for(const d of['L','R']){const f=s['f'+d];if(f){const ft=bones[ix[d+' Foot']];ft.getWorldQuaternion(qb);const keep=qb.clone();limb(d+' Thigh',d+' Calf',d+' Foot',toW(f,tg),dir(f.length>5?f.slice(3):[d=='L'?.25:-.25,0,1],pl),W);ft.parent.getWorldQuaternion(qh);const wq=qh.invert().multiply(keep);ft.quaternion.copy(wq);ft.updateMatrixWorld(true);if(s['t'+d])E(d+' Foot',s['t'+d])}const a=s['h'+d];if(a){tg.set(a[0]*H+pd.x*.9,a[1]*H+pd.y*.9,a[2]*H+pd.z*.9);limb(d+' UpperArm',d+' Forearm',d+' Hand',man.localToWorld(tg),dir(a.length>5?a.slice(3):[d=='L'?.6:-.6,-.5,-.6],pl),W);if(s['w'+d])E(d+' Hand',s['w'+d])}if(s['g'+d]!=null){}}};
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
const init=()=>{if(R)return R;R=new T.WebGLRenderer({antialias:true,alpha:true,stencil:true,powerPreference:'high-performance'});R.setClearColor(0,0);R.autoClear=true;R.outputColorSpace=T.LinearSRGBColorSpace;R.setPixelRatio(1);lite=(navigator.deviceMemory||8)<4||R.capabilities.maxTextureSize<8192;MAX=lite?2:3;Q1=Math.min(lite?1.5:2,devicePixelRatio||1);if(boot)q=Math.min(1.3,Q1);cv().style.cssText='position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none';cv().setAttribute('aria-hidden','true');
 cv().addEventListener('webglcontextlost',e=>{e.preventDefault();lost++;const c=cv();c.remove();for(const k in people)delete people[k];cast=[];view=null;frame=null;for(const k in envs)delete envs[k];R=null;S=null;W=HH=0;onlost?.(lost)});
 S=new T.Scene();C=new T.PerspectiveCamera(22,1,.1,60);const dt=new T.DepthTexture(1024,1024,T.UnsignedIntType);dt.compareFunction=T.LessEqualCompare;dt.magFilter=dt.minFilter=T.LinearFilter;shRT=new T.WebGLRenderTarget(1024,1024,{depthTexture:dt,depthBuffer:true,generateMipmaps:false});G.uSh.value=dt;LCam=new T.OrthographicCamera(-1.3,1.3,1.3,-1.3,.1,9);
 rfRT=new T.WebGLRenderTarget(256,512,{generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,samples:0});G.uEnv.value=blank();
 floor=new T.Mesh(new T.PlaneGeometry(9,9),new T.ShaderMaterial({vertexShader:FV,fragmentShader:FF,transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.OneFactor,blendDstAlpha:T.OneMinusSrcAlphaFactor,uniforms:{uSh:G.uSh,uSM:G.uSM,uShR:G.uShR,uFt:{value:Array.from({length:6},()=>new T.Vector4(9,9,1,0))},uA:{value:.5},uRf:{value:0},uRL:{value:1.4},uRe:{value:rfRT.texture},uShC:{value:V(.02,.02,.04)},uCt:{value:1}}}));floor.rotation.x=-Math.PI/2;floor.renderOrder=-20;S.add(floor);R.setRenderTarget(shRT);R.clear();R.setRenderTarget(null);return R};
const size=(w,h)=>{if(w==W&&h==HH)return;W=w;HH=h;R.setSize(w,h,false);const k=Math.max(3,Math.max(w,h)/640);rfRT.setSize(Math.max(8,Math.round(w/k)),Math.max(8,Math.round(h/k)))};
const swapM=(f)=>{const o=[];for(const p of cast)p.man.traverse(x=>{if(x.isMesh){o.push([x,x.material,x.visible]);f(x)}});return()=>{for(const[x,m,v]of o){x.material=m;x.visible=v}}};
const shadows=()=>{const fs=filmed()&&film.set.shadow,p0=cast[0]?.root.position,r=fs?fs.r:cast.length>1?1.75:1.25,c=fs?V(...fs.c):V(filmed()&&p0?p0.x:0,.95+(filmed()&&mode=='bed'?-.4:0),filmed()&&p0?p0.z:0);LCam.left=LCam.bottom=-r;LCam.right=LCam.top=r;LCam.position.copy(c).addScaledVector(G.uL.value,4.4);LCam.lookAt(c);LCam.updateProjectionMatrix();LCam.updateMatrixWorld(true);G.uSM.value.multiplyMatrices(LCam.projectionMatrix,LCam.matrixWorldInverse);G.uShR.value=.0075*1.25/r;const back=swapM(x=>{x.solid?x.material=x.dep:x.visible=false}),f=floor.visible,ex=hideFx();floor.visible=false;R.setRenderTarget(shRT);R.clear();R.render(S,LCam);back();floor.visible=f;ex()};
const hideFx=mir=>{const l=S.children.filter(o=>o.fx&&o.visible&&!(mir&&o.mirFx));l.forEach(o=>o.visible=false);return()=>l.forEach(o=>o.visible=true)};
const mirC=new T.PerspectiveCamera,FL=new T.Matrix4().makeScale(1,-1,1);
const mirror=()=>{const u=floor.material.uniforms;if(!(u.uRf.value>0)||!floor.visible)return;const cm=C;mirC.copy(cm,false);mirC.matrixAutoUpdate=false;mirC.matrixWorldAutoUpdate=false;mirC.matrixWorldInverse.multiplyMatrices(cm.matrixWorldInverse,FL);mirC.matrixWorld.copy(mirC.matrixWorldInverse).invert();mirC.projectionMatrix.copy(cm.projectionMatrix);G.uMir.value=1;const back=swapM(x=>{x._s=x.material.side;x.material.side=T.DoubleSide}),ex=hideFx();floor.visible=false;R.setRenderTarget(rfRT);R.clear();R.render(S,mirC);for(const p of cast)p.man.traverse(x=>{if(x.isMesh)x.material.side=x._s});back();ex();floor.visible=true;G.uMir.value=0};
const feetAt=()=>{const l=floor.material.uniforms.uFt.value;let i=0;const v=V(0,0,0);for(const p of cast)if(p.root.visible&&i<5)for(const s of['L','R']){p.at(s+' Foot',v);const y=Math.max(0,v.y-.09);l[i++].set(v.x+Math.sin(p.root.rotation.y)*.05,v.z+Math.cos(p.root.rotation.y)*.05,.13+y*.5,.75*Math.exp(-y*9)*p.u.uFade.value)}for(;i<6;i++)l[i].set(9,9,1,0)};
// film: a real 3D place around the people (film.js). the old way stays for pictures and for phones that can't do it
let film=null;const mirrorF=f=>{const cm=C;mirC.copy(cm,false);mirC.matrixAutoUpdate=false;mirC.matrixWorldAutoUpdate=false;mirC.matrixWorldInverse.multiplyMatrices(cm.matrixWorldInverse,FL);mirC.matrixWorld.copy(mirC.matrixWorldInverse).invert();mirC.projectionMatrix.copy(cm.projectionMatrix);f(mirC)};let mBack=null;
const peopleM=undo=>{if(undo){for(const p of cast)p.man.traverse(x=>{if(x.isMesh)x.material.side=x._s});mBack?.forEach(f=>f());mBack=null;G.uMir.value=0;return}G.uMir.value=1;mBack=[swapM(x=>{x._s=x.material.side;x.material.side=T.DoubleSide}),hideFx(1)]};
// a mirror on the wall: the same people once more, turned over through its plane
const rfC=new T.PerspectiveCamera,rfM=new T.Matrix4,reflectF=FM=>{const u=peopleM(),cm=C;rfC.copy(cm,false);rfC.matrixAutoUpdate=false;rfC.matrixWorldAutoUpdate=false;rfC.matrixWorldInverse.multiplyMatrices(cm.matrixWorldInverse,FM);rfC.matrixWorld.copy(rfC.matrixWorldInverse).invert();rfC.projectionMatrix.copy(cm.projectionMatrix);R.render(S,rfC);peopleM(1);R.clearStencil()};
const filmed=()=>film&&film.set&&!view&&film.can();
const render=to=>{if(!R)return;if(filmed()&&to!==0){S.updateMatrixWorld(true);if(cast.length)feetAt();const fv=floor.visible;floor.visible=false;G.uLin.value=1;film.draw({S,C,cast,w:W,h:HH,shadows,mirror:mirrorF,people:peopleM,reflect:reflectF,hooks:cast.length?r=>{for(const f of hooks.pre)f(r)}:null});G.uLin.value=0;floor.visible=fv;return}if(view){view.cam.aspect=W/HH;if(view.off!=null&&el){const h=el.clientHeight,w=el.clientWidth;view.cam.setViewOffset(w,h,Math.round(view.offx||0),Math.round(view.off),w,h)}else view.cam.updateProjectionMatrix();if(view.draw){view.draw(R,W,HH);return}R.setRenderTarget(null);R.clear();view.pre?.(R,W,HH);R.setRenderTarget(null);R.render(view.scene,view.cam);return}if(!cast.length){R.setRenderTarget(null);R.clear();return}S.updateMatrixWorld(true);if(cast.length){feetAt();shadows();for(const f of hooks.pre)f(R);mirror()}R.setRenderTarget(null);R.clear();R.render(S,C)};
// the camera is the one the place was photographed with. a layout only says where the feet and the head go, and what is sideways of the middle
let box=[.13,.67],shift=0,zoom=0,zt=0;const LAY={s:1,y0:0,x:0};
const fit=(w,h,fb,ft,o={})=>{const Hm=(o.tall||1.78),z=o.z||0;let s=(ft-fb)*h/Hm,y0=fb*h/s;if(z){const s2=mix(s,s*2.5,z),ey=(cast[0]?.h.eR[1]??1.64)*(cast[0]?.tall||1);y0=mix(fb*h/s,.60*h/s2-ey,z);s=s2}Object.assign(LAY,{s,y0,w,h});const st=filmed()&&film.set.shot;if(st){const q=typeof st=='function'?st(w/h):st;C.position.set(...q.p);C.up.set(0,1,0);C.lookAt(...q.a);C.near=q.near||.1;C.far=q.far||95;const f=C.near*Math.tan(q.f*Math.PI/360)*(q.wide&&w/h<q.wide?q.wide/(w/h):1);C.projectionMatrix.makePerspective(-f*w/h,f*w/h,f*(1+(q.y||0)),-f*(1-(q.y||0)),C.near,C.far);C.projectionMatrixInverse.copy(C.projectionMatrix).invert();C.updateMatrixWorld(true);return}const hc=1.32,d=6.4,n=.5,k=n/d,sx=(o.x??shift)*w/s;C.position.set(0,hc,d);C.rotation.set(0,0,0);const fr=filmed()?95:40;C.near=n;C.far=fr;C.updateMatrixWorld(true);const t=(h/s-y0-hc)*k,b=(-y0-hc)*k;C.projectionMatrix.makePerspective((-w/2/s-sx)*k,(w/2/s-sx)*k,t,b,n,fr);C.projectionMatrixInverse.copy(C.projectionMatrix).invert()};
const step=(dt,dry)=>{clock+=dt;if(window.GARM){const w=GARM.wind,g=filmed()?film.set.wind??.35:.35;w.t+=dt;w.a+=((w.gust>0?1.9:g*(.75+.5*Math.sin(clock*.7)*Math.sin(clock*.31+1)))-w.a)*Math.min(1,dt*2.2);if(w.gust>0)w.gust-=dt}if(!W||!R)return;if(!view){if(mode=='turn'&&cast.length){const p=cast[0];if(zt&&!p.held&&Math.abs(p.vel)<.0004)p.yaw+=(Math.round(p.yaw/6.2832)*6.2832-p.yaw)*.08;zoom+=(zt-zoom)*Math.min(1,dt*8);p.root.rotation.y=p.yaw+(p.face0??P0.face??0)+(filmed()&&film.set.yaw||0);for(let i=1;i<cast.length;i++){const c=cast[i];if(c.face0!=null)c.root.rotation.y=c.yaw+c.face0}}fit(W/q,HH/q,box[0],box[1],{z:zoom,tall:P0.tall})}frame?.(dt);for(const p of cast)p.update(dt);if(cast.length&&!view){S.updateMatrixWorld(true);cast.forEach((p,i)=>p.W3.move(dt,i))}if(filmed())film.step(dt);for(const f of hooks.post)f(dt);dry||render()};
const P0={face:0,tall:0};
const loop=n=>{raf=on?requestAnimationFrame(loop):0;const e=(n-last)/1e3||.016,dt=Math.min(.05,e);last=n;if(!on||!el||!R||document.hidden)return;if(filmed()&&e<.0105&&!odd){odd=1;last=n-e*1e3;return}odd=0;const w=el.clientWidth,h=el.clientHeight;if(!w||!h)return;size(Math.max(2,Math.round(w*q)),Math.max(2,Math.round(h*q)));
 // too slow for this phone: draw a little less sharp, never blocky
 // measured in real time, so a weak phone is helped within seconds. in a city it also draws fewer far houses, trees and shadows.
 // when it runs well again the sharpness comes back, but not over and over
 // it starts a little soft and gets sharp within a second or two, so the first moment never hangs. very slow pictures help at once
 vs=e>.10&&e<3?vs+1:0;if(vs>=3){vs=-2;boot=0;fast=n/1e3;slow=0;good=0;if(fast-upT<8)fails++;const lo=Math.min(1,devicePixelRatio||1);if(q>lo)q=lo;else if(filmed()&&film.qual>0)film.qual=0;else if(view&&thrift<3)thrift=3;else if(q>.75){q=.75;noRf=1;floor.material.uniforms.uRf.value=0}else if(q>.55)q=.55}
 if(boot&&good>.8){boot=0;good=0;upT=n/1e3;q=Q1}
 slow+=((e>.038?1:0)-slow)*Math.min(.25,Math.max(.04,e*1.2));good=e<.022?good+e:Math.max(0,good-e*2);if(good>5&&fails<2&&(q<Q1||thrift)){good=0;upT=n/1e3;if(thrift)thrift--;else q=Math.min(Q1,q*1.25)}if(slow>.75&&n/1e3-fast>2){fast=n/1e3;slow=0;if(fast-upT<8)fails++;const lo=Math.min(1.25,devicePixelRatio||1);if(q>lo)q=Math.max(lo,q*.8);else if(filmed()&&film.qual>0)film.qual=film.qual-1;else if(view&&thrift<3)thrift++;else if(!view&&floor.material.uniforms.uRf.value>0){noRf=1;floor.material.uniforms.uRf.value=0}else if(q>.75)q=Math.max(.75,q*.85)}try{step(dt)}catch(x){console.warn('stage',x.message);if(++errs>40)on=false}};let odd=0,errs=0,noRf=0,good=0,fails=0,upT=-99,Q1=2,boot=1,vs=0;
// hold a person and move sideways to turn them, everywhere in the app
const spinOn=(e,own=e)=>{e._own=own;if(e._t)return;e._t=1;let d=null;const pick=x=>{if(mode=='duo'&&cast.length>1){const r=e.getBoundingClientRect();return x.clientX-r.left<r.width/2?cast[0]:cast[1]}return mode=='turn'?cast[0]:null};
 e.addEventListener('pointerdown',x=>{e._spun=0;const p=el==e._own&&!view&&pick(x);if(!p||x.target.closest('button,a,input,.talk'))return;d={x:x.clientX,y:x.clientY,p,id:x.pointerId,y0:p.yaw,on:0}});
 e.addEventListener('pointermove',x=>{if(!d||x.pointerId!=d.id)return;const dx=x.clientX-d.x;if(!d.on){if(Math.hypot(dx,x.clientY-d.y)<7)return;if(Math.abs(x.clientY-d.y)>Math.abs(dx)*1.3){d=null;return}d.on=1;d.p.held=1;e._spun=1;try{e.setPointerCapture(x.pointerId)}catch{}}const n=d.y0+dx/95;d.p.vel=(n-d.p.yaw)*.6;d.p.yaw=n});
 const up=()=>{if(d?.on)d.p.held=0;d=null};e.addEventListener('pointerup',up);e.addEventListener('pointercancel',up);e.addEventListener('keydown',x=>{const p=el==e._own&&!view&&cast[0];if(p&&mode=='turn'&&/Arrow(Left|Right)/.test(x.key)){p.vel+=x.key=='ArrowLeft'?-.05:.05;x.preventDefault()}})};
const attach=(e,o={})=>{init();if(el!=e||!cv().isConnected){if(el&&el!=e&&cv().isConnected)try{hooks.leave?.(el,e)}catch{}el=e;o.after?o.after.after(cv()):e.prepend(cv())}spinOn(o.spin||e,e)};
// somebody can leave a page while they are still appearing. wherever they come next, they are there completely
const put=(...a)=>{for(const p of cast)if(!a.includes(p)){S.remove(p.root);p.soft()}cast=a;for(const p of a){const r=people[p.key];if(r)r.used=performance.now();S.add(p.root);if(p.u&&!p.u.uHolo.value){p.u.uDis.value.set(3,0);p.u.uFade.value=1}}trim()};
const turn=()=>{if(!cast.length)return;mode='turn';frame=null;view=null;for(const p of cast)p.clear();zoom=zt};
const setPlace=o=>{init();film?.use(null);place=o;for(let i=0;i<9;i++)G.uSH.value[i].fromArray(o.sh,i*3);G.uL.value.fromArray(o.key.d).normalize();G.uLC.value.setRGB(...o.key.c);G.uExp.value=o.exp||1;const f=floor.material.uniforms;f.uA.value=o.fa??.45;f.uRf.value=noRf?0:o.rf||0;f.uRL.value=o.rl??1.6;f.uShC.value.fromArray(o.fc||[.02,.02,.04]);if(o.env){if(envs[o.env])G.uEnv.value=envs[o.env];else tex(o.env,{wrap:1,an:1}).then(t=>{envs[o.env]=t;if(place==o)G.uEnv.value=t}).catch(()=>0)}};const envs={};
const tint=(a,b,k=.5)=>{G.uC1.value.set(a).multiplyScalar(k);G.uC2.value.set(b||a).multiplyScalar(k)};
const snap=(w,h,o={})=>{init();const sz=[W,HH],en=G.uEnv.value,p=cast[0],y=p.root.rotation.y,ps=p.root.position.clone(),vis=cast.map(c=>c.root.visible),v0=view,fv=floor.visible;view=null;size(w,h);cast.forEach((c,i)=>c.root.visible=i==0);p.root.rotation.y=o.turn??-.2;p.root.position.set(0,0,0);fit(w,h,o.fb??.035,o.ft??.965,{x:0,z:o.z||0});if(o.cam){C.position.set(...o.cam.p);C.up.set(0,1,0);C.lookAt(...o.cam.a);C.fov=o.cam.f;C.aspect=w/h;C.clearViewOffset?.();C.updateProjectionMatrix();C.updateMatrixWorld(true)}const ex=hideFx();floor.visible=!!o.floor;if(film&&place?.env&&envs[place.env])G.uEnv.value=envs[place.env];render(0);G.uEnv.value=en;const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(cv(),0,0);ex();floor.visible=fv;p.root.rotation.y=y;p.root.position.copy(ps);cast.forEach((c,i)=>c.root.visible=vis[i]);view=v0;if(sz[0])size(...sz);return c};
// one picture of somebody else in another place, while the person on the stage waits. nothing on the stage changes
const aside=(ps,f)=>{const old=cast,m=mode,z=zoom,ex=hideFx();for(const p of old)S.remove(p.root);cast=ps;try{for(const p of ps){S.add(p.root);const r=people[p.key];if(r)r.used=performance.now();p.root.rotation.y=(p.yaw||0)+(p.face0??0)+(filmed()&&film.set.yaw||0)}fit(W/q,HH/q,box[0],box[1],{z:0,tall:P0.tall});for(let k=0;k<9;k++){for(const p of ps)p.update(.03);S.updateMatrixWorld(true);ps.forEach((p,i)=>p.W3.move(.03,i))}render();return f(cv())}finally{ex();for(const p of ps)S.remove(p.root);cast=old;mode=m;zoom=z;for(const p of old)S.add(p.root);if(old.length)fit(W/q,HH/q,box[0],box[1],{z:zoom,tall:P0.tall})}};
// a photo of what is on the stage right now, with the place around it
const photo=(w,h)=>{const sz=[W,HH];size(w,h);render();const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(cv(),0,0,w,h);if(sz[0])size(...sz);return c};
return{maxP,more,dances,photo,aside,forget:f=>{delete got[f];for(const k in PACK)if(k==f||k.startsWith(f+'_'))delete PACK[k]},T,V,cl,mix,sm,still,NOISE,LIGHT,G,LAY,hooks,init,load,attach,put,turn,snap,step,render,size,trim,fit,setPlace,tint,tex,img,open,lin,P0,pat:()=>document.createElement('canvas'),
 get S(){return S},get C(){return view?.cam||C},get el(){return el},get cast(){return cast},get W(){return W},get H(){return HH},get t(){return clock},get ok(){try{return!!init()}catch{return false}},get R(){return R},get place(){return place},get floor(){return floor},set film(f){film=f},get film(){return film},get filmed(){return filmed()},feet:()=>floor.material.uniforms.uFt.value,NOISE,SHADOW,get lite(){return lite},get thrift(){return thrift},set thrift(v){thrift=v},get people(){return people},get made(){return made},
 set mode(m){mode=m},get mode(){return mode},set frame(f){frame=f},get frame(){return frame},set q(v){q=v},get q(){return q},set box(b){box=b},get box(){return box},set shift(v){shift=v},set view(v){view=v},get view(){return view},set onlost(f){onlost=f},
 real:null,zoom:z=>{zt=z},yaw:y=>{if(cast[0]){cast[0].yaw=y;cast[0].vel=0}},
 run:v=>{on=v;last=performance.now();if(v&&!raf)raf=requestAnimationFrame(loop);if(!v&&raf){cancelAnimationFrame(raf);raf=0}},get on(){return on},
 screen(v){const r=el.getBoundingClientRect(),p=v.clone().project(view?.cam||C);return[r.left+(p.x*.5+.5)*r.width,r.top+(.5-p.y*.5)*r.height,p.z]}}})();
