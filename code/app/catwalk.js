// the fashion show: where everybody arrives. a long shining runway, rows of people on both sides who film and watch,
// models who come out of the gate, turn and go back, soft boxes above, haze in the light. the future is in it for about two percent
const CATWALK=(()=>{
const{Kit,M,rbox,surf,plane,cyl,lathe,tube}=SET,{T,V,cl}=STAGE,lin=FILM.lin,RW=1.02,FY=-.20,ZB=-17,Z1=7,X=6.4,H=6.2;
const mx=(a,b,t)=>{const x=lin(a),y=lin(b);return x.map((v,i)=>v+(y[i]-v)*t)};
// cards: who sits there and who walks in the back are pictures of our own 3D people, cut out
const CV=`attribute vec4 iP,iU,iK;varying vec2 u,q;varying vec3 w;varying vec4 k;uniform float uT;const float L=11.6,SP=1.18;
void main(){q=uv;k=iK;u=iU.xy+vec2(uv.x,1.-uv.y)*iU.zw;vec3 p=iP.xyz;
 if(iK.z<.5){float s=iP.w,ph=iK.x*6.283;p+=vec3(s*(uv.x*1.111-.374),uv.y*1.52,0.);p.x+=uv.y*uv.y*(.016*sin(uT*.55+ph)+.007*sin(uT*1.7+ph*3.));p.y+=uv.y*.006*sin(uT*1.1+ph*2.);}
 else if(iK.z<1.5){// a model: forward on one lane, a turn, back on the other lane
  float t=uT*SP/L+iK.x,c=fract(t*.5)*2.,b=step(1.,c),f=fract(c),fr=floor(fract(uT*.862+iK.x*3.)*8.),n=iK.y*8.+fr+b*32.,cx=mod(n,21.),cy=floor(n/21.);
  float tu=smoothstep(.955,.995,f)*(1.-b)+(1.-smoothstep(.0,.035,f))*b,z=mix(-16.6,-5.0,b<.5?f:1.-f),x=mix(-.66,.66,smoothstep(.0,1.,b<.5?tu*.5:1.-tu*.5));
  float sq=mix(1.,.12,tu);u=vec2((cx+uv.x)*96./2048.,(400.+(cy+1.-uv.y)*192.)/1168.);p=vec3(x+(uv.x-.5)*.94*sq,(uv.y*1.88-.02),z);k.y=1.+.9*smoothstep(-15.,-16.6,z);k.w=smoothstep(-16.6,-16.2,z);}
 else if(iK.z<2.5){// a phone held up
  p+=vec3((uv.x-.5)*.070,(uv.y-.5)*.140,0.)+vec3(.010*sin(uT*.7+iK.x*40.),.012*sin(uT*.9+iK.x*31.),.0);}
 else{// a camera flash
  float t=uT*.31+iK.x*17.,f=fract(t),h=fract(sin(floor(t)*43.7+iK.x*91.)*4375.5);k.y=step(.62,h)*exp(-f*46.)*smoothstep(.0,.004,f);p+=vec3((uv.x-.5)*iK.w,(uv.y-.5)*iK.w,.05);if(k.y<.004)p=vec3(0.,-90.,0.);}
 w=p;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
CF=`varying vec2 u,q;varying vec3 w;varying vec4 k;uniform sampler2D map;uniform float uT,uFo,uCo,uMir;uniform vec3 c1,c2;
void main(){if(uMir>.5&&w.y<0.&&k.z>.5)discard;float d=distance(cameraPosition,w),coc=clamp(abs(1.-uFo/d)*uCo-.01,0.,1.);
 if(k.z>2.5){vec2 a=abs(q-.5)*2.;float r=length(a),s=exp(-r*r*18.)+.5*exp(-a.x*11.)*exp(-a.y*2.4)*step(r,1.)+.5*exp(-a.y*11.)*exp(-a.x*2.4);gl_FragColor=vec4(vec3(1.,.97,.93)*s*k.y*24.,0.);return;}
 if(k.z>1.5){vec2 a=abs(q-.5)*2.;if(max(a.x,a.y)>.97)discard;float e=step(max(a.x*1.02,a.y),.90);float m=.5+.5*sin(q.y*9.+uT*2.+k.x*30.);vec3 s=mix(vec3(.55,.60,.75),mix(c1,c2,m),.35)*(.45+.55*smoothstep(.8,.0,length(q-vec2(.5,.45))));gl_FragColor=vec4(s*e*k.y+vec3(.004),coc);return;}
 vec4 t=texture2D(map,u);if(t.a<.5||(k.z>.5&&k.w<.02))discard;vec3 c=pow(t.rgb*vec3(1.05,.965,1.03),vec3(2.2));
 if(k.z<.5){float in_=q.x;vec3 l=vec3(1.,.96,.92)*(.24+1.02*pow(in_,1.6)+.30*q.y)+mix(c1,c2,k.x)*.16*(1.-in_);c*=l*k.y;}else c*=vec3(1.12,1.07,1.02)*k.y*.95*(.86+.2*q.y);
 gl_FragColor=vec4(c,coc);}`;
let map=null;const tex_=()=>map??=STAGE.tex('pics/crowd.webp',{srgb:0}).then(t=>{return t}).catch(e=>{console.warn("audience",e.message);map=null;return null});
// what stands on the gate
const signs=(a,b)=>{const c=document.createElement('canvas');c.width=1024;c.height=320;const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,1024,320);g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';const fitT=(t,f,z,y,w)=>{do{g.font=f.replace('$',z);z-=3}while(g.measureText(t).width>w&&z>12);g.fillText(t,512,y)};fitT(a,'800 $px Syne,Outfit,sans-serif',150,b?122:166,940);g.fillStyle='#d8d4e4';if(b)fitT(b,'500 $px Outfit,sans-serif',66,246,900);return c};
// o: {pal:[4 colors], title, sub, spot}
const make=(o={})=>{const pal=o.pal||['#ff5fa8','#7b5cff','#ffd447'],sh=new Kit,pr=new Kit,so=new Kit,fl=new Kit,LZ=Z1-ZB,mz=(Z1+ZB)/2,wh={c:'#d6cedb',k:'gloss',r:.13},iv={c:'#d8cfdc',k:'paint',r:.72},bk={c:'#0d0c12',k:'metal',r:.38,m:1},cu={c:'#2b1f3f',k:'fabric',r:1};
 fl.add(plane(RW*2,LZ,.10),wh,M(0,0,mz));
 // the edge of the runway, with one fine line of light in it
 for(const s of[-1,1]){sh.add(rbox(.07,-FY,LZ,.012,.24),{c:'#d9d2de',k:'gloss',r:.25},M(s*(RW+.030),FY/2-.002,mz));so.add(rbox(.012,.014,LZ-.2,.004,.8),{c:mx(pal[s<0?0:1],'#ffffff',.55),k:'light',e:5.5},M(s*(RW-.052),.006,mz))}
 for(const s of[-1,1])sh.add(plane(X-RW,LZ,.34),{c:'#2c2636',k:'rug',r:1},M(s*(X+RW)/2,FY,mz));
 // benches in three rows, every row a step higher
 const ROW=[[1.66,0],[2.46,.17],[3.26,.36]];for(const s of[-1,1])ROW.forEach(([x,y],r)=>{const z0=-14.6,z1=4.4;if(r)sh.add(rbox(.80,y,z1-z0,.01,.5),{c:'#241f2e',k:'rug',r:1},M(s*(x+.08),FY+y/2,(z0+z1)/2));for(let z=z0;z<z1-.5;z+=2.46)pr.add(rbox(.40,.085,2.36,.02,.2),{c:'#f1ebf3',k:'leather',r:.42},M(s*x,FY+y+.41,z+1.18)),pr.add(rbox(.26,.37,2.2,.01,.3),{c:'#1a1722',k:'paint',r:.6},M(s*x,FY+y+.185,z+1.18))});
 // the gate: ivory ribs that open like a fan, a lit corridor behind it
 const L0=[],gz=ZB+1.2,gw=1.55,gh=3.05;for(const s of[-1,1])for(let i=0;i<9;i++){const w=.40,x=s*(gw/2+.24+i*.43),h=5.3-.10*i-.03*i*i;pr.add(rbox(w,h,.16+.05*i,.05,.22),iv,M(x,FY+h/2,gz+.16*i+.05,-s*(.16+.045*i)));if(i<8)so.add(rbox(.022,h-.5,.02,.004,.6),{c:mx(pal[(i+(s>0?1:0))%Math.min(3,pal.length)],'#ffffff',.10),k:'light',e:5.2},M(x+s*.215,FY+(h-.5)/2+.12,gz+.16*i+.17,-s*(.16+.045*i)))}for(const s of[-1,1])for(const[k,a]of[[0,1.6],[1,3.4]])L0.push({t:'area',p:[s*a,FY+.12,gz+1.5],u:[1.5,0,0],v:[0,0,.3],nm:[0,.8,-.75],c:lin(pal[(k+(s>0?1:0))%Math.min(3,pal.length)]),k:7.5,n:10});
 pr.add(rbox(gw+.5,5.3-gh,.18,.05,.2),iv,M(0,FY+gh+(5.3-gh)/2+.10,gz));so.add(surf(16,16,(u,v)=>[(u-.5)*(gw+.4),v*(gh+.3)+FY,gz-.95]),{c:[1,.965,.93],k:'light',e:2.3});for(const s of[-1,1])pr.add(rbox(.10,gh+.1,1.0,.02,.2),iv,M(s*(gw/2+.03),FY+gh/2,gz-.5));
 {const p=[],n=60,a=gw/2+.02,yb=gh+FY-.42;for(let i=0;i<=n;i++){const t=i/n;p.push(t<.34?[-a,FY+.05+t/.34*(yb-FY),.0]:t>.66?[a,FY+.05+(1-t)/.34*(yb-FY),0]:[Math.cos(Math.PI*(1-(t-.34)/.32))*a,yb+.05+Math.sin(Math.PI*(1-(t-.34)/.32))*.42,0])}so.add(tube(p,.017,150,8),{c:mx(pal[0],'#ffffff',.35),k:'light',e:9},M(0,0,gz+.13))}
 pr.add(rbox(3.0,.98,.10,.03,.3),{c:'#121016',k:'gloss',r:.2},M(0,FY+gh+.98,gz+1.30));so.add(surf(4,2,(u,v)=>[(u-.5)*2.84,v*.88,0]),{c:'#ffffff',k:'screen',e:2.2},M(0,FY+gh+.54,gz+1.36));for(const s of[-1,1])pr.add(tube([[s*1.2,FY+gh+1.4,gz+1.3],[s*1.2,H,gz+1.3]],.012,4,6),bk);
 // walls of heavy curtain, lit from below
 for(const s of[-1,1])sh.add(surf(170,14,(u,v)=>{const z=ZB+u*LZ;return[s*(X-.22+.13*Math.sin(z*6.1+Math.sin(z*1.7)*1.2)),FY+v*(H-FY),z]},{flip:s>0?0:1}),cu);sh.add(surf(60,14,(u,v)=>{const x=(u-.5)*2*X;return[x,FY+v*(H-FY),ZB-1.4+.12*Math.sin(x*6.1)]}),cu);sh.add(surf(12,8,(u,v)=>[(.5-u)*2*X,FY+v*(H-FY),Z1]),{c:'#19151f',k:'paint',r:.9});sh.add(plane(2*X,LZ+1.4,.7),{c:'#0c0a10',k:'paint',r:.95},M(0,H,mz-.7,0,Math.PI));
 // trusses, soft boxes and spots
 const L=[],bz=[];for(let z=-14.6;z<=.8;z+=2.55)bz.push(z);for(const s of[-1,1]){const x=s*1.62;for(const[dx,dy]of[[-.11,0],[.11,0],[0,.19]])pr.add(tube([[x+dx,4.62+dy,ZB+2.2],[x+dx,4.62+dy,4.6]],.018,30,6),bk);for(let z=ZB+2.4;z<4.5;z+=.52){pr.add(tube([[x-.11,4.62,z],[x,4.81,z+.26],[x+.11,4.62,z]],.008,6,5),bk);pr.add(tube([[x-.11,4.62,z],[x+.11,4.62,z+.26]],.008,3,5),bk)}
  for(let i=0;i<bz.length;i++){const z=bz[i]+1.25,m=M(x-s*.02,4.40,z,s*-.5,.5,0);pr.add(cyl(.085,.070,.30,18),bk,m);so.add(cyl(.066,.066,.012,18),{c:'#fff4e4',k:'light',e:s*(i%2?1:-1)>0?22:9},F_(m,M(0,-.156,0)))}}
 for(const z of bz){pr.add(rbox(.98,.10,1.74,.02,.3),bk,M(0,4.66,z));so.add(rbox(.90,.012,1.66,.004,.5),{c:'#fff8f0',k:'light',e:4.6},M(0,4.603,z));L.push({t:'area',p:[0,4.58,z],u:[.9,0,0],v:[0,0,1.66],nm:[0,-1,0],c:[1,.965,.92],k:7.2,n:12})}
 for(const s of[-1,1])for(let i=0;i<5;i++){const z=-13.6+i*3.7,c=lin(pal[(i+(s>0?1:0))%Math.min(3,pal.length)]);so.add(rbox(.10,.05,1.5,.01,.5),{c:mx(pal[(i+(s>0?1:0))%Math.min(3,pal.length)],'#ffffff',.15),k:'light',e:4},M(s*(X-.62),FY+.03,z));L.push({t:'area',p:[s*(X-.62),FY+.08,z],u:[.1,0,0],v:[0,0,1.5],nm:[s*.55,1,0],c,k:2.0,n:8})}
 L.push(...L0);L.push({t:'area',p:[0,FY+gh/2,gz-.7],u:[gw,0,0],v:[0,gh,0],nm:[0,0,1],c:[1,.95,.9],k:5,n:12});L.push({t:'area',p:[0,2.9,6.4],u:[7,0,0],v:[0,2.2,0],nm:[0,-.25,-1],c:[1,.97,.94],k:3.2,n:16});
 const w=(c,m,s)=>lin(c).map(v=>(v*m+(1-m))*s),s=SET.make({box:[[-X,FY,ZB-1.5],[X,H,Z1]],shell:sh,props:pr,soft:so,floor:fl,photo:signs(o.title||'SEASON ONE',o.sub||''),lights:L,fd:.02,key:{p:[-1.7,4.7,4.6],at:[0,.75,-.9],d:[-.32,.78,1.0],fov:46,c:[1,.965,.92],k:3.0,soft:.004,edge:1},c2:pal[1],ao:34,probe:[0,1.35,.4],fill:[2.3,2.2,2.05],amb:1.1,people:{d:[-.36,.66,.70],c:[2.75,2.62,2.45],s1:w(pal[0],.75,1.0),s2:w(pal[1],.75,1.0)},focus:6.4,coc:.62,look:{dof:2.5,air:.030,glow:.045,exp:.56,sat:1.24,con:.50,vig:.42,grain:.02,lo:[.01,-.01,.05],hi:[.03,.01,-.01],beams:[{p:[-1.55,4.55,-3.2],a:[.0,.7,.0],w:.952,c:w(pal[0],.35,4.2)},{p:[1.55,4.55,-3.2],a:[0,.7,0],w:.952,c:w(pal[1],.35,4.2)},{p:[.9,4.7,3.0],a:[0,.8,0],w:.955,c:[1.0,.95,.9]}]}});
 // the audience
 const g=new T.InstancedBufferGeometry().copy(new T.PlaneGeometry(1,1)),I=[],r=seeded('front row'+(o.title||'')),U=(n)=>[(n%14)*146/2048,Math.floor(n/14)*200/1168,146/2048,200/1168];let last=-1;
 for(const sd of[-1,1])ROW.forEach(([x,y],ro)=>{let z=3.9-(ro%2)*.3;while(z>-14.4){let n=0;do n=Math.floor(r()*21);while(n==last);last=n;if(ro<1||r()<.94)I.push([[sd*(x+.02),FY+y-.012,z,-sd],U(n),[r(),[1.02,.62,.40][ro]*(.85+.3*r()),0,0],z]);if(r()<.24)I.push([[sd*(x-.40),FY+y+1.02+r()*.18,z+.04,1],[0,0,1,1],[r(),1.5+r()*1.5,2,0],z+.05]);if(r()<.30)I.push([[sd*(x-.25),FY+y+1.18+r()*.15,z+.1,1],[0,0,1,1],[r(),1,3,.55+r()*.45],z+.2]);z-=.60+r()*.10}});
 for(let i=0;i<4;i++)I.push([[0,0,-9,1],[0,0,1,1],[[0,.5,.25,.75][i]*2+.06*i,i,1,1],-9]);
 I.sort((a,b)=>a[3]-b[3]);const I1=I.filter(q=>q[2][2]!=3),at=(n,k)=>g.setAttribute(n,new T.InstancedBufferAttribute(new Float32Array(I1.flatMap(q=>q[k])),4));at('iP',0);at('iU',1);at('iK',2);g.instanceCount=I1.length;
 const c3=h=>V(...lin(h)),mt=new T.ShaderMaterial({vertexShader:CV,fragmentShader:CF,side:T.DoubleSide,uniforms:{map:{value:null},uT:s.u.uT,uFo:s.u.uFo,uCo:s.u.uCo,uMir:s.u.uMir,c1:{value:c3(pal[0])},c2:{value:c3(pal[1])}},transparent:true,depthWrite:true,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.ZeroFactor,blendSrcAlpha:T.OneFactor,blendDstAlpha:T.ZeroFactor}),cr=new T.Mesh(g,mt);cr.frustumCulled=false;cr.renderOrder=5;cr.visible=false;
 // flashes add light, everything else covers
 const g2=g.clone(),m2=mt.clone();m2.uniforms=mt.uniforms;m2.blendDst=T.OneFactor;m2.blendSrcAlpha=T.ZeroFactor;m2.blendDstAlpha=T.OneFactor;m2.depthWrite=false;const fz=I.filter(q=>q[2][2]==3);for(const[n,k]of[['iP',0],['iU',1],['iK',2]])g2.setAttribute(n,new T.InstancedBufferAttribute(new Float32Array(fz.flatMap(q=>q[k])),4));g2.instanceCount=fz.length;const cf=new T.Mesh(g2,m2);cf.frustumCulled=false;cf.renderOrder=6;cf.visible=false;s.scene.add(cr,cf);
 let ok=0;tex_().then(t=>{if(t&&!s.dead){mt.uniforms.map.value=t;ok=1}});const hide=f=>(...a)=>{cr.visible=cf.visible=false;try{return f(...a)}finally{cr.visible=!!ok;cf.visible=!!ok&&!STAGE.still}};s.ibl=hide(s.ibl);s.occ=hide(s.occ);const fr=s.free;s.free=()=>{s.dead=1;g.dispose();g2.dispose();mt.dispose();m2.dispose();fr()};
 // other colors, the same hall
 s.tint=p=>{mt.uniforms.c1.value.copy(c3(p[0]));mt.uniforms.c2.value.copy(c3(p[1]));s.look.beams[0].c=w(p[0],.4,4.2);s.look.beams[1].c=w(p[1],.4,4.2);const G=STAGE.G;if(FILM.set==s){G.uC1.value.setRGB(...w(p[0],.75,1));G.uC2.value.setRGB(...w(p[1],.75,1))}};
 s.kind='show';s.RW=RW;return s};
const F_=(a,b)=>a.clone().multiply(b);
return{make,RW,lost(){map=null}}})();
