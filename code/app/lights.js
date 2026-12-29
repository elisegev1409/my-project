// every vote is a small light that floats to the person it is for and settles there. soft, nothing shoots across the screen
const LIGHTS=(()=>{
const c=document.getElementById('fx'),g=c.getContext('2d'),still=matchMedia('(prefers-reduced-motion:reduce)').matches;let L=[],K=[],raf=0,last=0,q=1,W=0,H=0;const SP={};
const sprite=k=>SP[k]??=(()=>{const s=document.createElement('canvas');s.width=s.height=64;const x=s.getContext('2d'),G=x.createRadialGradient(32,32,0,32,32,32);G.addColorStop(0,'#ffffff');G.addColorStop(.2,'#ffffff');G.addColorStop(.34,k);G.addColorStop(.62,k+'44');G.addColorStop(1,k+'00');x.fillStyle=G;x.fillRect(0,0,64,64);return s})();
const size=()=>{q=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;if(c.width!=Math.round(W*q)||c.height!=Math.round(H*q)){c.width=Math.round(W*q);c.height=Math.round(H*q)}};
const wake=()=>{if(!raf){last=0;raf=requestAnimationFrame(draw)}};
const draw=n=>{const dt=Math.min(.05,last?(n-last)/1e3:.016);last=n;size();g.setTransform(q,0,0,q,0,0);g.clearRect(0,0,W,H);
 L=L.filter(o=>{o.t+=dt;if(o.t<0)return 1;const u=o.t/o.d;if(u>=1){K.push({x:o.tx,y:o.ty,k:o.k,t:0,w:o.w});try{o.hit?.()}catch{}return 0}if(typeof o.to=='function'){const p=o.to();o.tx=p[0]+o.jx;o.ty=p[1]+o.jy}const e=u<.5?2*u*u:1-(2-2*u)**2/2,v=1-e,x=v*v*o.x+2*v*e*o.cx+e*e*o.tx+Math.sin(u*7+o.r)*6*(1-u),y=v*v*o.y+2*v*e*o.cy+e*e*o.ty,s=o.w*(7+3*Math.sin(u*3.14));g.globalAlpha=Math.min(1,u*6);for(let i=1;i<4;i++){const e2=Math.max(0,e-i*.035),v2=1-e2;g.globalAlpha=Math.min(1,u*6)*(.34-i*.09);g.drawImage(sprite(o.k),v2*v2*o.x+2*v2*e2*o.cx+e2*e2*o.tx-s*.4,v2*v2*o.y+2*v2*e2*o.cy+e2*e2*o.ty-s*.4,s*.8,s*.8)}g.globalAlpha=Math.min(1,u*6);g.drawImage(sprite(o.k),x-s/2,y-s/2,s,s);return 1});
 K=K.filter(o=>{o.t+=dt;const u=o.t/.5;if(u>=1)return 0;const r=(8+o.w*8)*(1-(1-u)**3);g.globalAlpha=(1-u)*.7;g.strokeStyle=o.k;g.lineWidth=2.4*(1-u)+.4;g.beginPath();g.arc(o.x,o.y,r,0,7);g.stroke();return 1});
 g.globalAlpha=1;if(L.length||K.length)raf=requestAnimationFrame(draw);else{raf=0;g.clearRect(0,0,W,H)}};
return{
 // side -1 comes from the left, 1 from the right, 0 from both; to is a point or a function that returns one
 vote(o){size();if(L.length>60){o.hit?.();return}const s=o.side||(Math.random()<.5?-1:1),x=o.from?o.from[0]:s<0?-20:W+20,y=o.from?o.from[1]:H*(.25+Math.random()*.6),p=typeof o.to=='function'?o.to():o.to,jx=(Math.random()-.5)*(o.spread??46),jy=(Math.random()-.5)*(o.spread??46)*1.3;if(still){setTimeout(()=>{o.hit?.()},(o.delay||0)*1e3);return}L.push({x,y,to:o.to,jx,jy,tx:p[0]+jx,ty:p[1]+jy,cx:(x+p[0])/2+(Math.random()-.5)*W*.2,cy:Math.min(y,p[1])-H*(.02+Math.random()*.10),k:o.color,t:-(o.delay||0),d:o.dur||(.75+Math.random()*.35),w:o.w||(2+Math.random()*1.6),r:Math.random()*6,hit:o.hit});wake()},
 clear(){L.forEach(o=>{try{o.hit?.()}catch{}});L=[];K=[];wake()},get busy(){return L.length}}})();
const BUZZ=p=>{try{BUZZ.on!==false&&navigator.userActivation?.hasBeenActive!==false&&navigator.vibrate?.(p)}catch{}};
