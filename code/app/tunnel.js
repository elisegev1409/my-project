// the light tunnel: a runway inside flowing silk and rings of light that never stops moving.
// every color, the folds, the speed and the metal can be changed, so every person and every page gets their own
const TUNNEL=(()=>{
const T=STAGE.T,{V,cl}=STAGE,lin=FILM.lin,A=2.05,B=2.35,CY=1.5,NN=2.5,L=3.1,FAR=-58,SG=(x,e)=>Math.sign(x)*Math.abs(x)**e;
const p0=Math.asin((CY/B)**(NN/2)),X=(f,d=0)=>{const a=-p0+f*(Math.PI+2*p0),c=t=>[A*SG(Math.cos(t),2/NN),CY+B*SG(Math.sin(t),2/NN)],[x,y]=c(a),[x1,y1]=c(a-.002),[x2,y2]=c(a+.002),l=Math.hypot(x2-x1,y2-y1)||1,nx=-(y2-y1)/l,ny=(x2-x1)/l;return[x+nx*d,y+ny*d,nx,ny]};
const LOOKS={
 // name, five colors that flow into each other, haze, the glow at the end, folds [per meter, wave, twist, speed], rings [spacing, speed, power], silk [shine, metal], floor, grading
 sunrise:{n:'Sunrise silk',c:['#ff5c86','#ff8a4d','#ffd27a','#ff7fc4','#a06bff'],fog:'#ff9a86',end:'#fff0d2',fo:[3.1,.62,.42,.5],rg:[.62,1.1,1],si:[.30,.30],fl:'#4a0f2c',lo:[.05,-.02,.09],hi:[.06,.01,-.05]},
 aqua:{n:'Aqua splash',c:['#38dfe6','#4a8dff','#8ff5d6','#2f62ff','#c9f8ff'],fog:'#58cfe6',end:'#eafffb',fo:[2.6,.8,.30,.42],rg:[.5,.9,1],si:[.26,.38],fl:'#042a4a',lo:[-.03,.01,.09],hi:[.03,.02,-.02]},
 candy:{n:'Candy',c:['#ff77c6','#a48fff','#6fd6ff','#ffe07a','#ff94b4'],fog:'#d49bff',end:'#fff0fa',fo:[2.9,.7,.36,.46],rg:[.7,1.2,1],si:[.34,.22],fl:'#34124f',lo:[.03,-.01,.08],hi:[.04,.0,.0]},
 violet:{n:'Ultraviolet',c:['#7a2bff','#ff2e9a','#2a4bff','#b04dff','#19c8ff'],fog:'#6a35ff',end:'#ff9ae0',fo:[3.4,.66,.52,.55],rg:[.8,1.4,1.1],si:[.24,.42],fl:'#150a3c',lo:[.02,-.02,.12],hi:[.05,-.01,.04]},
 emerald:{n:'Emerald and gold',c:['#0fbf7a','#ffc845','#0a8f8a','#7be05a','#ffe08a'],fog:'#23a67a',end:'#fff0b8',fo:[2.8,.75,.34,.4],rg:[.55,.85,1],si:[.28,.4],fl:'#03281f',lo:[-.02,.03,.03],hi:[.07,.04,-.05]},
 citrus:{n:'Citrus',c:['#ff8a1f','#ffd21f','#b6f03a','#ff4f7a','#ffb03b'],fog:'#ffa03a',end:'#fff6c8',fo:[3,.7,.3,.46],rg:[.65,1,1],si:[.34,.2],fl:'#4d1c08',lo:[.05,.0,.04],hi:[.05,.03,-.06]},
 ocean:{n:'Deep cobalt',c:['#1636ff','#00c2ff','#5b2bff','#12e2c0','#3f6bff'],fog:'#1f4dff',end:'#9fe8ff',fo:[2.4,.85,.44,.4],rg:[.6,1,1.1],si:[.2,.5],fl:'#04093a',lo:[-.02,-.01,.12],hi:[.02,.03,.03]},
 rose:{n:'Rose gold',c:['#ff8f8a','#ffc7a8','#e85a8a','#ffb07a','#c86bd8'],fog:'#f08a8a',end:'#fff0e0',fo:[2.5,.9,.28,.36],rg:[.5,.8,1],si:[.24,.46],fl:'#3f1526',lo:[.05,-.01,.05],hi:[.05,.02,-.03]}};
const COM=STAGE.NOISE+`float pw(float x,float e){return pow(max(x,1e-5),e);}vec3 ok(vec3 c){return vec3(c.r>=0.&&c.r<200.?c.r:0.,c.g>=0.&&c.g<200.?c.g:0.,c.b>=0.&&c.b<200.?c.b:0.);}
uniform float uT,uS,uMi;uniform vec3 uP[5],uFog,uEnd;uniform vec2 uBend;uniform vec4 uFo;uniform vec3 uRg;uniform vec2 uSi;uniform float uDn,uDuo;uniform vec4 uFi;
const float L=3.1,RR=2.08,CY=1.5;
vec2 bnd(float z){float d=min(0.,z+3.);return uBend*d*d;}
vec3 pal(float x){x=fract(x)*5.;int i=int(x);float f=x-float(i);f=f*f*(3.-2.*f);return mix(uP[i],uP[(i+1)%5],f);}
float rI(float k){float a=.5+.5*sin(k*uRg.x+uT*uRg.y),b=.5+.5*sin(k*uRg.x*.37-uT*uRg.y*.6+2.);return uRg.z*(.16+.84*a*a*(.35+.65*b));}
// a battle: one half in my color, the other half in theirs
float gX=0.;vec3 two(float k){return mix(uP[0],uP[2],smoothstep(-.5,.5,gX+.26*sin(k*1.3+uT*.5)));}vec3 fogC(){return uDuo>.5?two(0.)*.26:uFog;}
vec3 rC(float k){return(uDuo>.5?two(k):pal(k*.115+uT*.016))*rI(k);}
// what the rings throw on something that stands at z
vec3 rings(float z,float nz,float s){float k=floor((uS-z)/L);vec3 c=vec3(0.);for(int i=-1;i<=2;i++){float q=k+float(i),d=uS-q*L-z;c+=rC(q)*(.5+.5*clamp(nz*sign(d)*min(1.,abs(d)*1.4)+.35,0.,1.))/(1.+d*d/(s*s));}return c;}
// what a shiny surface sees when it looks along r: the rings, blurred by how rough it is
vec3 look(vec3 p,vec3 r,float ro){vec2 o=vec2(p.x,p.y-CY),d=r.xy;float a=dot(d,d)+1e-4,b=dot(o,d),c=dot(o,o)-RR*RR,s=(-b+sqrt(max(0.,b*b-a*c)))/a;s=min(s,90.);float g0=gX;gX=p.x+r.x*s;float z=p.z+r.z*s,w=.07+ro*ro*1.5+ro*s*.10,k=floor((uS-z)/L+.5);vec3 e=vec3(0.);for(int i=-1;i<=1;i++){float q=k+float(i),h=z-(uS-q*L);e+=rC(q)*exp(-h*h/(w*w));}
 float hy=p.y+r.y*s;vec3 bg=(uDuo>.5?two(z*.2):pal(z*.03+.1))*.16*(.6+.5*sin(hy*2.+z));e=mix(e*(.11/w)*3.2+bg,fogC()*.7,1.-exp(-max(0.,s-5.)*.035));gX=g0;return e;}
vec3 air(vec3 c,float d){return mix(c,fogC(),1.-exp(-max(0.,d-7.)*uDn));}
float coc(float d){return clamp(abs(1.-6.4/max(d,.5))*1.12-.02,0.,1.);}
// how the silk falls: folds that wind around the tunnel and keep flowing
float fold(vec2 q){float t=uT*uFo.w,a=N2(vec2(q.x*.33+3.,q.y*.15+t*.20)),b=N2(vec2(q.x*.95-7.,q.y*.36+t*.34)),h=q.x*uFo.x+q.y*uFo.z+t*.9+(a-.5)*uFo.y*9.+(b-.5)*1.9,f=.5+.5*sin(h);f=f*f*(1.5-.5*f);return f*.84+.16*(.5+.5*sin(h*2.63+b*9.+q.y*.7))*(.35+.65*a);}
`;
const WV=COM+`attribute vec2 pn;attribute vec2 q;varying vec3 w;varying vec2 uq;varying vec2 vn;varying float hh;void main(){uq=q;vn=pn;hh=fold(q);vec3 p=position;p.xy+=pn*(hh*.15);p.xy+=bnd(p.z);w=p;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`;
const WF=COM+`varying vec3 w;varying vec2 uq;varying vec2 vn;varying float hh;
void main(){gX=w.x-bnd(w.z).x;float e=.022,h=fold(uq),hx=fold(uq+vec2(e,0.))-h,hz=fold(uq+vec2(0.,e*2.))-h;vec2 n2=normalize(vn);vec3 n=normalize(vec3(n2,0.)-vec3(n2.y,-n2.x,0.)*hx/e*.17+vec3(0.,0.,1.)*hz/(e*2.)*.17),E=normalize(cameraPosition-w);float dist=length(w-cameraPosition);
 // satin: a very fine weave
 vec2 wv=uq*vec2(210.,170.);float fw=max(fwidth(wv.x),fwidth(wv.y)),wk=smoothstep(1.6,.4,fw);n=normalize(n+.10*wk*(H2(floor(wv))-.5));
 vec3 al=pal(uq.y*.020+uq.x*.030+N2(uq*vec2(.22,.10)+uT*.035)*.26+uT*.010);if(uDuo>.5)al=two(w.z*.35)*(.72+.56*N2(uq*.8));
 vec3 li=rings(w.z,n.z,1.15)*1.9*(1.-.35*uFi.a)+uFog*.24+uFi.rgb*.75/(1.+.30*dot(w-vec3(0.,1.,0.),w-vec3(0.,1.,0.)));float ao=mix(.24,1.,smoothstep(-.05,.62,h));
 float nv=max(dot(n,E),0.),F=mix(uSi.y,1.,pw(1.-nv,4.)*.8);vec3 r=reflect(-E,n),s=look(w,r,uSi.x),s2=look(w,normalize(r+vec3(0.,0.,.25)),uSi.x*1.9);
 vec3 c=al*li*ao*(1.-uSi.y*.45)+(s*.72+s2*.5)*mix(al*1.25,vec3(1.),pw(1.-nv,4.)*.6)*F*ao*1.5;
 // light shining through the thin cloth
 c+=al*al*(.10+.22*smoothstep(.4,1.,h))*(.6+.7*rI(floor((uS-w.z)/L+.5)));
 gl_FragColor=vec4(ok(air(c,dist)),coc(dist));}`;
// the rings: metal arches with a groove and a light in it
const RV=COM+`attribute vec3 pn;attribute float em;attribute float k;varying vec3 w,N;varying float m,kk;void main(){float kq=k+floor(uS/L);vec3 p=position;p.z+=uS-kq*L;p.xy+=bnd(p.z);w=p;N=pn;m=em;kk=kq;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`;
const RF=COM+`varying vec3 w,N;varying float m,kk;void main(){gX=w.x-bnd(w.z).x;float dist=length(w-cameraPosition);vec3 c;if(m>.5){vec3 q=rC(kk);vec3 E=normalize(cameraPosition-w);float f=pw(dot(normalize(N),E),1.5);c=q*(5.+9.*f)+dot(q,vec3(.33))*2.2*f*f;}else{vec3 n=normalize(N),E=normalize(cameraPosition-w);float br=N2(vec2(atan(w.y-CY,w.x)*90.,w.z*400.));n=normalize(n+(br-.5)*.12);float nv=max(dot(n,E),0.),F=.62+.38*pw(1.-nv,5.);vec3 al=mix(vec3(.93,.90,.92),pal(kk*.115+.3),.35);c=al*(look(w,reflect(-E,n),.30)*F*1.25+rings(w.z+.0,n.z,.5)*.32+uFog*.06);}gl_FragColor=vec4(ok(air(c,dist)),coc(dist));}`;
// the floor: dark lacquer that mirrors everything, with the shadow of the person
const FLV=COM+`varying vec3 w;varying vec4 cp;void main(){vec3 p=position;p.xy+=bnd(p.z);w=p;cp=projectionMatrix*viewMatrix*vec4(p,1.);gl_Position=cp;}`;
const FLF=`#define TAPS 14
`+COM+STAGE.SHADOW+`varying vec3 w;varying vec4 cp;uniform sampler2D uRe;uniform vec3 uFl,uKC;uniform vec4 uFt[6];uniform float uRfl;
void main(){vec3 E=normalize(cameraPosition-w);float dist=length(w-cameraPosition),x=w.x-bnd(w.z).x;gX=x;vec2 u=cp.xy/cp.w*.5+.5;
 // a lacquer floor is never perfectly flat or clean
 vec2 g=w.xz*vec2(1.,1.);float n1=N2(g*3.1),n2=N2(g*38.),wipe=N2(vec2(g.x*2.+g.y*.6,g.y*.35)*4.),ro=.10+.26*n1*wipe+.05*n2;vec2 dn=vec2(N2(g*5.+3.)-.5,N2(g*5.+9.)-.5)*.007;
 float F=.05+.95*pw(1.-max(E.y,0.),5.),l=1.+ro*6.2*smoothstep(0.,6.,dist);vec3 r=(textureLod(uRe,u+dn,l).rgb*.5+textureLod(uRe,u+dn*1.6+vec2(0.,.004),l+1.).rgb*.32+textureLod(uRe,u+dn*.4+vec2(0.,.012),l+2.).rgb*.18);
 float seam=smoothstep(.012,.0,abs(fract(w.z/L-uS/L+.5)-.5)*L)+0.;
 float s=shade(w,3.),k=0.;for(int i=0;i<6;i++){vec2 q=(w.xz-uFt[i].xy)/vec2(uFt[i].z);k+=uFt[i].w*exp(-dot(q,q));}float oc=1.-min(.88,k);
 vec3 li=rings(w.z,0.,1.5)*.42+uFog*.08+uKC*(.35*exp(-dot(w.xz,w.xz)*.42))*mix(.12,1.,s);li+=uFi.rgb*3.*exp(-dot(w.xz,w.xz)*1.3);vec3 c=uFl*li*oc*1.7+r*mix(uRfl,1.,F)*mix(.55,1.,oc)*(1.-ro*.6)*mix(.62,1.,s);
 c*=1.-seam*.35;
 // lines of light along both sides
 float ed=abs(abs(x)-1.60);vec3 ec=pal(w.z*.03+uT*.05);if(uDuo>.5)ec=x<0.?uP[0]:uP[2];float run=.45+.55*pow(.5+.5*sin(w.z*.9+uT*2.2),4.);c+=ec*(smoothstep(.030,.012,ed)*8.*run+exp(-ed*9.)*.55*run);
 gl_FragColor=vec4(ok(air(c,dist)),coc(dist));}`;
// far away the tunnel opens into light that turns slowly
const EV='varying vec2 v;'+COM+'void main(){v=position.xy;vec3 p=vec3(position.xy*vec2(7.),0.)+vec3(0.,1.5,-57.);p.xy+=bnd(-57.);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}';
const EF='varying vec2 v;'+COM+'void main(){float r=length(v)+1e-3,a=atan(v.y,v.x);float s=.5+.5*sin(a*3.+log(r)*4.5+uT*.7),q=N2(vec2(a*1.5+log(r)*2.+uT*.3,log(r)*3.-uT*.5));gX=v.x*2.2;vec3 c=mix(fogC(),uEnd,exp(-r*2.2)*(1.-.55*uDuo))*(1.1+1.6*exp(-r*r*7.))+(uDuo>.5?two(log(r)):pal(a*.16+log(r)*.3+uT*.05))*s*q*.9;gl_FragColor=vec4(c,.9);}';
// dust and sparks drifting through the light
const DV=COM+`attribute vec4 sd;varying vec2 v;varying vec3 c;varying float al;uniform float uNear,uPx;void main(){v=position.xy;float t=uT*(.05+.08*sd.w)*uSp0();vec3 p;`.replace('*uSp0()','')+`p.z=uNear>.5?mix(.5,4.3,fract(sd.z+t*.8)):mix(-20.,-.4,fract(sd.z+t*.55));float a=sd.x*6.283+uT*(.10+.10*sd.w)+p.z*.12,r=mix(.25,1.75,sqrt(sd.y));p.xy=vec2(cos(a)*r,1.7+sin(a)*r*.92);p.x+=.16*sin(uT*.7+sd.w*40.);p.y+=.14*sin(uT*.5+sd.x*50.);p.xy+=bnd(p.z);
 vec4 q=viewMatrix*vec4(p,1.);float d=-q.z,cc=abs(1.-6.4/d),s0=mix(.006,.017,sd.w*sd.w),s=s0+(uNear>.5?cc*.030:0.);float tw=pow(.5+.5*sin(uT*(1.5+3.*sd.y)+sd.x*60.),6.);al=(s0*s0)/(s*s)*(uNear>.5?.9:1.);gX=p.x;float zl=smoothstep(0.,.12,fract(sd.z+t))*1.;c=mix(uDuo>.5?two(0.):pal(sd.x+uT*.02),vec3(1.),.35)*(1.2+9.*tw)*(uNear>.5?.55:1.)*(rings(p.z,0.,1.4)*.8+.25);q.xy+=position.xy*s;gl_Position=projectionMatrix*q;}`;
const DF='varying vec2 v;varying vec3 c;varying float al;void main(){float r=length(v);if(r>1.)discard;float a=smoothstep(1.,.55,r)*(.65+.35*smoothstep(.3,.95,r));gl_FragColor=vec4(c*a*al,0.);}';
// comets of light that race along the silk, always at the walls, never over the person
const CV=COM+`attribute vec4 sd;varying vec2 v;varying vec3 c;varying float d0;void main(){v=vec2(position.x,position.y*.5+.5);float sp=mix(2.6,7.5,sd.y*sd.y),len=mix(1.6,5.,sd.w)*(.55+sp*.10),span=44.,z1=5.-mod(sd.z*span-uT*sp-uS*.6,span);z1=5.-(5.-z1);float a=sd.x*6.283+.10*sin(uT*.23+sd.w*30.),rx=mix(1.50,1.82,fract(sd.w*7.3)),ry=rx*1.10;vec2 o=vec2(cos(a)*rx,CY+sin(a)*ry);if(o.y<.10)o.y=.10+.25*fract(sd.x*9.);
 float z=z1-len*(1.-v.y),tw=a+uFo.z*.16*(z-z1);vec3 p=vec3(o+vec2(cos(tw)-cos(a),sin(tw)-sin(a))*rx,z);p.xy+=bnd(z);vec4 q=viewMatrix*vec4(p,1.),q2=viewMatrix*vec4(p+vec3(0.,0.,.05),1.);vec2 sdv=normalize(vec2(-(q2.y/q2.z-q.y/q.z),q2.x/q2.z-q.x/q.z)+1e-6);float w=mix(.010,.024,sd.w)*(1.+.0*sp);q.xy+=sdv*position.x*w*3.2;d0=-q.z;
 gX=p.x;float fade=smoothstep(-38.,-26.,z1)*smoothstep(2.4,-.4,z1);c=mix(uDuo>.5?two(0.):pal(sd.x*1.7+uT*.02),vec3(1.),.06)*(3.6+7.*sd.y)*fade;gl_Position=projectionMatrix*q;}`;
const CF='varying vec2 v;varying vec3 c;varying float d0;void main(){float x=abs(v.x),b=exp(-x*x*22.)+exp(-x*x*4.5)*.16,y=clamp(v.y,0.,1.),t=pow(y,2.4)*smoothstep(1.,.965,y);float h=smoothstep(.80,1.,v.y);gl_FragColor=vec4((c+h*h*dot(c,vec3(.33))*vec3(.6))*b*t*exp(-d0*.03),0.);}';
// the same place as light from every side, for the people in it
const IF=COM+`varying vec2 v;uniform vec3 uFl,uKC;void main(){float ph=(v.x-.5)*6.28319,th=v.y*3.14159;vec3 d=vec3(sin(ph)*sin(th),cos(th),-cos(ph)*sin(th)),p=vec3(0.,1.05,.0),c;
 float up=1.;if(d.y<-.02){float s=-p.y/d.y;vec3 h=p+d*s;if(abs(h.x)<1.75){gX=h.x;vec3 r=vec3(d.x,-d.y,d.z);c=uFl*(rings(h.z,0.,1.5)*.6+.1)+look(h,r,.35)*.38+uKC*.035;gl_FragColor=vec4(c,1.);return;}}
 vec3 r=look(p,d,.22);vec2 o=vec2(p.x,p.y-CY),e=d.xy;float a=dot(e,e)+1e-4,b=dot(o,e),q=dot(o,o)-RR*RR,s=min((-b+sqrt(max(0.,b*b-a*q)))/a,60.);vec3 h=p+d*s;float an=atan(h.y-CY,h.x)*RR;vec3 al=pal(h.z*.020+an*.030+uT*.010);gX=h.x;if(uDuo>.5)al=two(h.z*.35);
 c=r*1.5+al*(rings(h.z,0.,.92)*1.1+fogC()*.13);c=air(c,s+3.);
 // two big soft lamps in front, like in a film studio
 float k1=smoothstep(.80,.93,dot(d,normalize(vec3(.75,.42,.62)))),k2=smoothstep(.84,.95,dot(d,normalize(vec3(-.85,.30,.52))));c+=uKC*(k1*1.5+k2*.45);c+=uKC*.25*smoothstep(.90,.97,d.y);c=mix(c,vec3(dot(c,vec3(.3,.55,.15))),.30);gl_FragColor=vec4(ok(c),1.);}`;
return{LOOKS,make(){
 const P5=Array.from({length:5},()=>V(1,1,1)),u={uT:{value:0},uS:{value:0},uMi:{value:0},uP:{value:P5},uFog:{value:V(1,1,1)},uEnd:{value:V(1,1,1)},uBend:{value:new T.Vector2()},uFo:{value:new T.Vector4()},uRg:{value:V(0,0,0)},uSi:{value:new T.Vector2()},uDn:{value:.016},uDuo:{value:0},uFl:{value:V(0,0,0)},uKC:{value:V(3,2.8,2.5)},uRe:{value:null},uFt:{value:STAGE.feet()},uRfl:{value:.34},uSh:STAGE.G.uSh,uSM:STAGE.G.uSM,uShR:STAGE.G.uShR,uFi:STAGE.G.uFi};
 const S=new T.Scene,F=new T.Scene,G=[],sm=(v,f,o={})=>{const m=new T.ShaderMaterial({vertexShader:v,fragmentShader:f,uniforms:{...u,...o.u},side:T.DoubleSide,...o.m});G.push(m);return m},add=(g,m,to=S)=>{G.push(g);const x=new T.Mesh(g,m);x.frustumCulled=false;to.add(x);return x},geo=(o,ix)=>{const g=new T.BufferGeometry;for(const k in o)g.setAttribute(k,new T.BufferAttribute(new Float32Array(o[k][0]),o[k][1]));if(ix)g.setIndex(ix);return g};
 // the silk
 {const n=150,m=170,p=[],nn=[],q=[],ix=[];let al=0,px=null;const arc=[];for(let i=0;i<=n;i++){const[x,y]=X(i/n);if(px)al+=Math.hypot(x-px[0],y-px[1]);px=[x,y];arc.push(al)}for(let j=0;j<=m;j++){const f=j/m,z=5.6-(63.6)*(f*.35+.65*f*f);for(let i=0;i<=n;i++){const[x,y,a,b]=X(i/n);p.push(x,y,z);nn.push(a,b);q.push(arc[i],z)}}for(let j=0;j<m;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i,b=a+n+1;ix.push(a,b,a+1,b,b+1,a+1)}add(geo({position:[p,3],pn:[nn,2],q:[q,2]},ix),sm(WV,WF))}
 // the rings
 {const n=84,pr=[[0,-.15],[.05,-.15],[.08,-.12],[.08,-.05],[.055,-.036],[.055,.036],[.08,.05],[.08,.12],[.05,.15],[0,.15]],p=[],nn=[],em=[],ix=[];for(let s=0;s<pr.length-1;s++){const[a0,z0]=pr[s],[a1,z1]=pr[s+1],l=Math.hypot(a1-a0,z1-z0),nr=(z1-z0)/l,nz=-(a1-a0)/l,b=p.length/3;for(let i=0;i<=n;i++)for(const[a,z]of[[a0,z0],[a1,z1]]){const[x,y,nx,ny]=X(i/n,a+.10);p.push(x,y,z);nn.push(nx*nr,ny*nr,nz);em.push(0)}for(let i=0;i<n;i++){const q=b+i*2;ix.push(q,q+1,q+2,q+1,q+3,q+2)}}for(let j=0;j<=8;j++){const t=j/8*Math.PI*2;for(let i=0;i<=n;i++){const[x,y,nx,ny]=X(i/n,.182+Math.cos(t)*.026);p.push(x,y,Math.sin(t)*.026);nn.push(nx*Math.cos(t),ny*Math.cos(t),Math.sin(t));em.push(1)}}const tb=p.length/3-9*(n+1);for(let j=0;j<8;j++)for(let i=0;i<n;i++){const q=tb+j*(n+1)+i,w=q+n+1;ix.push(q,w,q+1,w,w+1,q+1)}const g=geo({position:[p,3],pn:[nn,3],em:[em,1]},ix),N=29,k=new Float32Array(N);for(let i=0;i<N;i++)k[i]=i-2;g.setAttribute('k',new T.InstancedBufferAttribute(k,1));g.isInstancedBufferGeometry=true;g.instanceCount=N;add(g,sm(RV,RF))}
 // the floor
 {const n=8,m=90,p=[],ix=[];for(let j=0;j<=m;j++)for(let i=0;i<=n;i++){const f=j/m;p.push((i/n*2-1)*1.86,0,5.6-63.6*(f*.4+.6*f*f))}for(let j=0;j<m;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i,b=a+n+1;ix.push(a,b,a+1,b,b+1,a+1)}u._fl=add(geo({position:[p,3]},ix),sm(FLV,FLF))}
 add(new T.PlaneGeometry(2,2),sm(EV,EF));
 const comets=n=>{const g=new T.PlaneGeometry(2,2,1,14),a=new Float32Array(n*4);for(let i=0;i<n;i++){a[i*4]=(i+.2+.6*Math.random())/n;a[i*4+1]=Math.random();a[i*4+2]=((i*.618)%1);a[i*4+3]=Math.random()}g.setAttribute('sd',new T.InstancedBufferAttribute(a,4));g.isInstancedBufferGeometry=true;g.instanceCount=n;const x=add(g,sm(CV,CF,{m:{transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,blendSrcAlpha:T.ZeroFactor,blendDstAlpha:T.OneFactor}}));x.renderOrder=4;return x};u._co=comets(22);
 const dust=(n,near,to)=>{const g=new T.PlaneGeometry(2,2),a=new Float32Array(n*4);for(let i=0;i<n*4;i++)a[i]=Math.random();g.setAttribute('sd',new T.InstancedBufferAttribute(a,4));g.isInstancedBufferGeometry=true;g.instanceCount=n;const x=add(g,sm(DV,DF,{u:{uNear:{value:near}},m:{transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,blendSrcAlpha:T.ZeroFactor,blendDstAlpha:T.OneFactor}}),to);x.renderOrder=5;return x};dust(170,0,S);dust(46,1,F);
 const im=FILM.mat(IF,u);const dim=(c,m)=>{const l=c[0]*.2126+c[1]*.7152+c[2]*.0722;return c.map(v=>v*Math.min(1.6,m/Math.max(l,1e-3)))};let tgt=null,cur=null,t=0,walk=0,flow=.42,bend=[.0011,.00035];
 const o={scene:S,front:F,u,look:{dof:2.1,air:.020,glow:.050,ab:.08,exp:.98,sat:1.16,con:.40,vig:.36,grain:.022,beams:[]},
  ibl(R,to,pass){pass(im,to)},mir(v){u._fl.visible=!v;u.uMi.value=v},floor(tx){u.uRe.value=tx},
  // change to another look. it flows over, it never jumps
  theme(l,now){const q=typeof l=='string'?LOOKS[l]||LOOKS.sunrise:l;const c=q.c.map(lin);tgt={p:c,fog:dim(lin(q.fog),.085),end:dim(lin(q.end),.36),fo:q.fo,rg:[q.rg[0],q.rg[1],q.rg[2]*1.35],si:q.si,fl:lin(q.fl).map(v=>v*1.25+.004),lo:q.lo,hi:q.hi,duo:q.duo?1:0};cur=q;if(now||!u.uP.value[0]._s)o.ease(1);return o},
  ease(k){if(!tgt)return;const e=(a,b)=>a+(b-a)*k;u.uP.value.forEach((v,i)=>{v._s=1;const c=tgt.p[i];v.set(e(v.x,c[0]),e(v.y,c[1]),e(v.z,c[2]))});for(const[n,c]of[['uFog',tgt.fog],['uEnd',tgt.end],['uFl',tgt.fl],['uRg',tgt.rg]]){const v=u[n].value;v.set(e(v.x,c[0]),e(v.y,c[1]),e(v.z,c[2]))}const f=u.uFo.value;f.set(e(f.x,tgt.fo[0]),e(f.y,tgt.fo[1]),e(f.z,tgt.fo[2]),e(f.w,tgt.fo[3]));u.uSi.value.set(e(u.uSi.value.x,tgt.si[0]),e(u.uSi.value.y,tgt.si[1]));u.uDuo.value=tgt.duo;const K=o.look;K.lo=(K.lo||tgt.lo).map((v,i)=>e(v,tgt.lo[i]));K.hi=(K.hi||tgt.hi).map((v,i)=>e(v,tgt.hi[i]));
   const p=u.uP.value,h=i=>[p[i].x,p[i].y,p[i].z],w=(c,m,s)=>c.map(v=>(v*m+(1-m))*s);K.beams=[{p:[1.35,4.1,2.4],a:[0,.75,0],w:.955,c:w(tgt.fog,.3,.8)},{p:[-1.75,3.8,-3],a:[.05,1.0,0],w:.955,c:w(h(0),.85,5)},{p:[1.75,3.8,-3],a:[-.05,1.0,0],w:.955,c:w(h(tgt.duo?2:3),.85,5)}];
   const G=STAGE.G;G.uL.value.set(.60,.70,.46).normalize();G.uLC.value.setRGB(2.9,2.74,2.52);G.uC1.value.setRGB(...h(0)).multiplyScalar(1.35);G.uC2.value.setRGB(...h(tgt.duo?2:3)).multiplyScalar(1.35)},
  walk(v){walk=v},
  step(dt){t+=dt;u.uT.value=t;o.ease(1-Math.exp(-dt*2.2));u.uS.value=(u.uS.value+(walk||flow)*dt);if(u.uS.value>1e4*L)u.uS.value-=1e4*L;u.uBend.value.set(Math.cos(t*.11)*.0026,.0007+Math.sin(t*.14)*.0009)},
  free(){for(const x of G)x.dispose();im.dispose()}};
 return o}}})();
