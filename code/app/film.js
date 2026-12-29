// the film camera. a real, moving 3D place around the person: light that bounces, mirrors in the floor, depth of field,
// glow, light beams in the air and color grading. a "set" is the place, FILM is the camera
const FILM=(()=>{
const T=STAGE.T,{V,cl,mix,sm}=STAGE,lin=h=>{const c=new T.Color(h);return[c.r,c.g,c.b]};
const QV='varying vec2 v;void main(){v=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}';
const TAIL='uniform sampler2D a;uniform vec2 px;varying vec2 v;';
let R=null,W=0,H=0,set=null,hdr=null,rt=null,qs,qm,qc,time=0,busy=false,qual=2;
const mk=(w,h,o={})=>new T.WebGLRenderTarget(Math.max(4,Math.round(w)),Math.max(4,Math.round(h)),{type:T.HalfFloatType,format:T.RGBAFormat,minFilter:o.mip?T.LinearMipmapLinearFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:!!o.depth,stencilBuffer:!!o.sten,samples:o.s||0,generateMipmaps:!!o.mip,wrapS:o.wrap?T.RepeatWrapping:T.ClampToEdgeWrapping});
const mat=(fs,u,o={})=>new T.ShaderMaterial({vertexShader:QV,fragmentShader:fs,uniforms:u,depthTest:false,depthWrite:false,blending:o.add?T.CustomBlending:T.NoBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,defines:o.d||{}});
const can=()=>{if(hdr!=null)return hdr;R=STAGE.R;if(!R)return false;const e=R.extensions;hdr=!!(e.get('EXT_color_buffer_float')||e.get('EXT_color_buffer_half_float'));if(hdr){qc=new T.OrthographicCamera(-1,1,1,-1,0,1);qm=new T.Mesh(new T.PlaneGeometry(2,2));qm.frustumCulled=false;qs=new T.Scene();qs.add(qm);build()}return hdr};
const pass=(m,to,clear)=>{qm.material=m;R.setRenderTarget(to);const a=R.autoClear;R.autoClear=!!clear;R.render(qs,qc);R.autoClear=a};
let M={};
const build=()=>{const t=()=>({value:null}),p=()=>({value:new T.Vector2()}),f=x=>({value:x});
 M={
 // half size with the blur amount in alpha
 half:mat(TAIL+'void main(){vec4 s=vec4(0.);float w=0.;for(int i=0;i<4;i++){vec4 c=texture2D(a,v+(vec2(float(i&1),float(i>>1))-.5)*px);c=c.r+c.g+c.b<1e4?min(c,vec4(24.)):vec4(0.);float k=1./(1.+max(c.r,max(c.g,c.b))*.25);s+=c*k;w+=k;}gl_FragColor=s/w;}',{a:t(),px:p()}),
 // soft round blur like a real lens. bright lights in the back become discs
 dof:mat(TAIL+`uniform float mr;void main(){vec4 c=texture2D(a,v);float cr=c.a;vec3 s=c.rgb;float w=1.;for(int i=1;i<TAPS;i++){float f=sqrt(float(i)/float(TAPS)),t=float(i)*2.39996;vec2 o=vec2(cos(t),sin(t))*f*mr;vec4 q=texture2D(a,v+o*px);float d=f*mr,k=smoothstep(d-1.5,d+1.,max(min(q.a,cr*1.6)*mr,.6));s+=q.rgb*k;w+=k;}gl_FragColor=vec4(s/w,cr);}`,{a:t(),px:p(),mr:f(14)},{d:{TAPS:34}}),
 // fills the small holes between the samples
 fill:mat(TAIL+'void main(){vec4 c=texture2D(a,v);vec3 s=c.rgb*2.;float w=2.;for(int i=0;i<8;i++){float t=float(i)*.7854;vec4 q=texture2D(a,v+vec2(cos(t),sin(t))*px*1.7);s+=q.rgb;w+=1.;}gl_FragColor=vec4(mix(c.rgb,s/w,smoothstep(.05,.25,c.a)),c.a);}',{a:t(),px:p()}),
 back:mat(TAIL+'uniform sampler2D b;void main(){vec4 s=texture2D(a,v),q=texture2D(b,v);gl_FragColor=vec4(mix(s.rgb,q.rgb,smoothstep(.02,.16,s.a)),1.);}',{a:t(),b:t(),px:p()}),
 down0:mat(TAIL+'uniform float th;void main(){vec3 s=vec3(0.);float w=0.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec3 c=texture2D(a,v+vec2(x,y)*px*1.0).rgb;c=c.r+c.g+c.b<1e4?min(c,vec3(40.)):vec3(0.);float l=max(c.r,max(c.g,c.b)),k=1./(1.+l);c*=smoothstep(th*.35,th*1.5,l);s+=c*k;w+=k;}gl_FragColor=vec4(s/w,1.);}',{a:t(),px:p(),th:f(.8)}),
 down:mat(TAIL+'void main(){vec3 s=texture2D(a,v).rgb*.125;for(int i=0;i<4;i++){vec2 d=vec2(float(i&1),float(i>>1))*2.-1.;s+=texture2D(a,v+d*px).rgb*.125+texture2D(a,v+d*px*2.).rgb*.03125;}for(int i=0;i<4;i++){float t=float(i)*1.5708;s+=texture2D(a,v+vec2(cos(t),sin(t))*px*2.).rgb*.0625;}gl_FragColor=vec4(s,1.);}',{a:t(),px:p()}),
 up:mat(TAIL+'uniform sampler2D b;uniform float k;void main(){vec3 s=vec3(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){float w=(2.-abs(float(x)))*(2.-abs(float(y)))/16.;s+=texture2D(a,v+vec2(x,y)*px).rgb*w;}gl_FragColor=vec4(texture2D(b,v).rgb+s*k,1.);}',{a:t(),b:t(),px:p(),k:f(1)}),
 // light beams: how much lit air every pixel looks through, with the shadow of the person in it
 beam:mat(`#define TAPS 1
varying vec2 v;uniform mat4 iPV;uniform vec3 cam,bp[3],bd[3],bc[3];uniform float ba[3];uniform float t,dens;uniform vec2 rg;`+STAGE.NOISE+STAGE.SHADOW+`
float s1(vec3 w){vec4 p=uSM*vec4(w,1.);vec3 q=p.xyz*.5+.5;if(q.x<0.||q.y<0.||q.x>1.||q.y>1.||q.z>1.)return 1.;return texture(uSh,vec3(q.xy,q.z-.002));}
void main(){vec4 f=iPV*vec4(v*2.-1.,1.,1.);vec3 d=normalize(f.xyz/f.w-cam);float z0=(rg.x-cam.z)/d.z,z1=(rg.y-cam.z)/d.z;float j=fract(52.9829189*fract(dot(gl_FragCoord.xy+t*37.,vec2(.06711056,.00583715))));vec3 s=vec3(0.);float st=(z1-z0)/float(STEPS);
for(int i=0;i<STEPS;i++){vec3 p=cam+d*(z0+st*(float(i)+j));if(p.y<0.)break;float n=.55+.9*N2(p.xy*1.7+vec2(t*.05,-t*.07)+p.z*1.3)*N2(p.zy*2.3-t*.06+5.);
 for(int b=0;b<3;b++){vec3 q=p-bp[b];float l=length(q),c=dot(q/l,bd[b]),k=smoothstep(ba[b],mix(ba[b],1.,.75),c)*(1.2/(1.+l*l*.16));if(k>.001)s+=bc[b]*k*n*(b==0?s1(p):1.);}}
gl_FragColor=vec4(s*abs(st)*dens,1.);}`,{iPV:{value:new T.Matrix4()},cam:{value:V(0,0,0)},bp:{value:[V(0,0,0),V(0,0,0),V(0,0,0)]},bd:{value:[V(0,0,0),V(0,0,0),V(0,0,0)]},bc:{value:[V(0,0,0),V(0,0,0),V(0,0,0)]},ba:{value:[.9,.9,.9]},t:f(0),dens:f(.2),rg:{value:new T.Vector2(2.4,-7)},uSh:STAGE.G.uSh,uSM:STAGE.G.uSM,uShR:STAGE.G.uShR},{d:{STEPS:18}}),
 // the light of the place in every direction, gathered for soft light
 irr:mat(`varying vec2 v;uniform sampler2D a;void main(){float ph=(v.x-.5)*6.28319,th=v.y*3.14159;vec3 n=vec3(sin(ph)*sin(th),cos(th),-cos(ph)*sin(th)),u=normalize(abs(n.y)<.9?cross(n,vec3(0.,1.,0.)):cross(n,vec3(1.,0.,0.))),w=cross(n,u),s=vec3(0.);for(int i=0;i<48;i++){float r=(float(i)+.5)/48.,t=float(i)*2.39996,c=sqrt(1.-r),q=sqrt(r);vec3 d=u*cos(t)*q+w*sin(t)*q+n*c;s+=min(textureLod(a,vec2(atan(d.x,-d.z)*.1591549+.5,acos(clamp(d.y,-1.,1.))*.3183099),3.).rgb,vec3(12.));}gl_FragColor=vec4(s/48.,1.);}`,{a:t()}),
 // the finished picture: glow, air, film curve, colors, corners, grain
 end:mat(`varying vec2 v;uniform sampler2D a,b,c;uniform float exp,kb,kc,t,gr,vig,sat,con,al;uniform vec3 lo,mi,hi,wash;uniform vec2 px;uniform float ab;
vec3 aces(vec3 x){x=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777)*x;vec3 p=x*(x+.0245786)-.000090537,q=x*(.983729*x+.4329510)+.238081;return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*(p/q),0.,1.);}
void main(){vec2 d=v-.5;float r2=dot(d,d);vec2 o=d*r2*ab*px*60.;vec3 k=vec3(texture2D(a,v+o).r,texture2D(a,v).g,texture2D(a,v-o).b);k+=texture2D(b,v).rgb*kb+texture2D(c,v).rgb*kc+wash;
 k*=exp;k=mix(aces(k),k/(k+.62)*1.12,.30);float l=dot(k,vec3(.2126,.7152,.0722));k=max(vec3(0.),mix(vec3(l),k,sat));
 // colors in the dark, the middle and the bright parts are tinted separately
 float s=1.-smoothstep(0.,.42,l),h=smoothstep(.45,1.,l),m=1.-s-h;k*=1.+(lo*s+mi*m+hi*h);k+=lo*s*.035;
 k=1.055*pow(clamp(k,0.,1.),vec3(.41667))-.055;k=mix(k,k*k*(3.-2.*k),con);k*=1.-vig*smoothstep(.12,.62,r2*1.25);
 float g=fract(sin(dot(gl_FragCoord.xy+fract(t)*vec2(913.,371.),vec2(12.9898,78.233)))*43758.5453)-.5;k+=g*gr*(1.-.6*l);gl_FragColor=vec4(k,1.);}`,{a:t(),b:t(),c:t(),px:p(),exp:f(1),kb:f(.1),kc:f(1),t:f(0),gr:f(.035),vig:f(.3),sat:f(1.12),con:f(.25),al:f(1),ab:f(1),lo:{value:V(0,0,0)},mi:{value:V(0,0,0)},hi:{value:V(0,0,0)},wash:{value:V(0,0,0)}})}};
const free=()=>{if(rt)for(const k in rt)[].concat(rt[k]).forEach(x=>x.dispose());rt=null};
const size=(w,h)=>{if(rt&&w==W&&h==H)return;free();W=w;H=h;const s=qual>1?4:qual?2:0;rt={env:mk(w,h,{depth:1,s:qual?2:0}),half:mk(w/2,h/2),dof:mk(w/2,h/2),main:mk(w,h,{depth:1,sten:1,s}),mir:mk(w/2,h/2,{depth:1,mip:1,s:qual>1?4:0}),beam:mk(w/4,h/4),bl:[],bu:[]};let a=w/2,b=h/2;for(let i=0;i<6;i++){rt.bl.push(mk(a,b));if(i)rt.bu.push(mk(a*2,b*2));a/=2;b/=2}};
const ibl={a:null,i:null};
const pm=new T.Matrix4,run=(m,a,to,o={})=>{const u=m.uniforms;if(u.a)u.a.value=a.texture||a;if(u.px&&a.width)u.px.value.set(1/a.width,1/a.height);for(const k in o)u[k].value=o[k];pass(m,to)};
// s: {S people, C camera, cast, mirror(fn), shadows()}. to: null for the screen
const draw=(s,to=null)=>{if(!set||!can())return false;if(!rt||s.w!=W||s.h!=H)size(s.w,s.h);busy=true;const g=set.look,ac=R.autoClear;
 ibl.a??=mk(128,64,{mip:1,wrap:1});ibl.i??=mk(32,16,{wrap:1});set.ibl(R,ibl.a,pass);run(M.irr,ibl.a,ibl.i);STAGE.G.uEnv.value=ibl.a.texture;STAGE.G.uIrr.value=ibl.i.texture;
 s.shadows();
 // what the floor mirrors: the place and the people upside down
 s.mirror(cam=>{R.setRenderTarget(rt.mir);R.autoClear=true;set.mir?.(1);R.render(set.scene,cam);R.autoClear=false;s.people();R.render(s.S,cam);s.people(1);set.mir?.(0);R.autoClear=true});
 set.floor?.(rt.mir.texture);
 R.setRenderTarget(rt.env);R.autoClear=true;R.render(set.scene,s.C);R.autoClear=false;
 run(M.half,rt.env,rt.half);run(M.dof,rt.half,rt.dof,{mr:g.dof*H/850*(qual?1:.7)});run(M.fill,rt.dof,rt.half);
 M.back.uniforms.b.value=rt.half.texture;run(M.back,rt.env,rt.main);
 // the picture of the place is flat now, people stand in front of it
 R.setRenderTarget(rt.main);R.clearDepth();if(set.occ)set.occ(R,s.C,s.reflect);s.hooks?.(R);R.setRenderTarget(rt.main);R.render(s.S,s.C);if(set.front&&qual){R.setRenderTarget(rt.main);R.render(set.front,s.C)}
 // glow
 run(M.down0,rt.main,rt.bl[0],{th:g.th??.9});for(let i=1;i<6;i++)run(M.down,rt.bl[i-1],rt.bl[i]);let u=rt.bl[5];for(let i=4;i>=0;i--){M.up.uniforms.b.value=rt.bl[i].texture;run(M.up,u,rt.bu[i],{k:g.spread??.9});u=rt.bu[i]}
 // light beams
 if(g.beams&&qual){const b=M.beam.uniforms;pm.multiplyMatrices(s.C.projectionMatrix,s.C.matrixWorldInverse).invert();b.iPV.value.copy(pm);b.cam.value.setFromMatrixPosition(s.C.matrixWorld);g.beams.forEach((q,i)=>{if(i>2)return;b.bp.value[i].set(...q.p);b.bd.value[i].set(q.a[0]-q.p[0],q.a[1]-q.p[1],q.a[2]-q.p[2]).normalize();b.bc.value[i].set(...q.c);b.ba.value[i]=q.w});for(let i=g.beams.length;i<3;i++)b.bc.value[i].set(0,0,0);b.t.value=time;b.dens.value=g.air??.2;pass(M.beam,rt.beam)}
 const e=M.end.uniforms;e.b.value=u.texture;e.c.value=rt.beam.texture;e.kc.value=g.beams&&qual?1:0;e.kb.value=g.glow??.1;e.exp.value=g.exp??1;e.t.value=time;e.gr.value=g.grain??.035;e.vig.value=g.vig??.3;e.sat.value=g.sat??1.12;e.con.value=g.con??.25;e.ab.value=g.ab??1;e.lo.value.set(...(g.lo||[0,0,0]));e.mi.value.set(...(g.mi||[0,0,0]));e.hi.value.set(...(g.hi||[0,0,0]));run(M.end,rt.main,to);
 R.autoClear=ac;R.setRenderTarget(null);busy=false;return true};
return{can,draw,mk,mat,pass,QV,lin,free,size,get M(){return M},get rt(){return rt},get set(){return set},use(s){if(set&&set!=s)set.leave?.();set=s;s?.enter?.();return s},step(dt){time+=dt;set?.step?.(dt,time)},get t(){return time},
 set qual(q){if(q==qual)return;qual=q;free()},get qual(){return qual},lost(){hdr=null;rt=null;set=null;ibl.a=ibl.i=null;M={}},get ibl(){return ibl}}})();
STAGE.film=FILM;
