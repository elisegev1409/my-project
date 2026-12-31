// node photo.mjs outdir ids|all [px] : a photo of every piece of the catalog, taken from the same 3D clothes that people wear
import{chromium}from'playwright';import fs from'fs';
const[,,out='/tmp/photo',want='all',PX='380']=process.argv;fs.mkdirSync(out,{recursive:true});
const L=JSON.parse(fs.readFileSync('/home/claude/work/v9/tools/list9.json')).filter(x=>x.w3&&(want=='all'||want.split(',').includes(x.id)||want.split(',').includes(x.w3[0])));
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:500,height:600}});p.on('console',m=>{const t=m.text();if(/error/i.test(m.type())&&!/404/.test(t)||/THREE/.test(t))console.log(m.type(),t.slice(0,1500))});p.on('pageerror',e=>console.log('PAGE',e.message.slice(0,600),(e.stack||'').slice(0,400)));
await p.goto('http://localhost:8123/w.html?i=10,9&sc=studio&pal=b9c2cf,d9d4c8,ffffff');await p.evaluate(()=>window.go);
await p.evaluate(async()=>{FILM.qual=2;GARM.calm=1;const[F,M]=STAGE.cast;window.PH={w:F,m:M};for(const P of[F,M])P.gaze=0;STAGE.setPlace({...PLACE.studio,env:'places/studio_e.webp',key:{d:[-.40,.55,.76],c:[1.62,1.60,1.57]},exp:1.0});await new Promise(r=>setTimeout(r,1500))});
let n=0;const t0=Date.now();
for(const x of L){try{
const u=await p.evaluate(async([x,PX])=>{const[k,c,e]=x.w3,sho=x.part=='shoe',wo=x.g=='w'||x.g!='m'&&['adress','kdress','maxi','blouse','crop','mini','midi','leggings','heel','flat'].includes(k),P=PH[wo?'w':'m'],one=GARM.CUT[k]?.one,bot=GARM.CUT[k]?.b;
STAGE.put(P);const L=sho?{top:['plain','#888888'],tc:'tee',bot:['plain','#888888'],bc:'shorts',sh:[k,...c]}:bot?{top:['plain','#888888'],tc:'tee',bot:{pt:c,...(e||{})},bc:k,sh:['low','#eeeeee']}:{top:{pt:c,...(e||{})},tc:k,bot:['plain','#888888'],bc:'jeans',sh:['low','#eeeeee']};
P.face0=0;P.yaw=0;P.look(L);await P.ready;P.gaze=0;P.play('breathe',0,1);for(let i=0;i<16;i++){P.update(.045);P.root.updateMatrixWorld(true);P.W3.move(.045,0)}
const W=P.W3,keep=sho?W.S.sho:bot?W.S.bot:W.S.top,vis=[];P.root.traverse(o=>{if(o.isMesh){vis.push([o,o.visible]);o.visible=o==keep.x}});
if(bot){keep.U.uTk.value=9;keep.U.uHm.value.fill(9);keep.U.uDpt.value=0}
// how big is it on the body
keep.geo.computeBoundingBox();P.root.updateMatrixWorld(true);const pos=keep.geo.attributes.position,V=STAGE.V(0,0,0),lo=[9,9,9],hi=[-9,-9,-9];for(let i=0;i<pos.count;i+=3){V.fromBufferAttribute(pos,i);keep.x.applyBoneTransform(i,V);if(sho&&V.x<0)continue;V.toArray().forEach((v,j)=>{lo[j]=Math.min(lo[j],v);hi[j]=Math.max(hi[j],v)})}
const c0=[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,(lo[2]+hi[2])/2],w=hi[0]-lo[0],h=hi[1]-lo[1],px=+PX;let cam,W_,H_;
if(sho){W_=Math.round(px*1.18);H_=Math.round(px*.86);const d=1.25;cam={p:[c0[0]+.86*d,c0[1]+.34*d,c0[2]+.62*d],a:[0,c0[1]*.92,c0[2]-.015],f:2*Math.atan(.150/d)*57.3}}
else{const k_=Math.max(h,w*1.02),d=4.2;W_=Math.round(px*Math.min(1,Math.max(.55,(w+.05)/ (h+.05))));H_=px;if(w>h){W_=px;H_=Math.round(px*(h+.05)/(w+.05))}cam={p:[c0[0],c0[1]+.10,c0[2]+d],a:c0,f:2*Math.atan((h+.045)/2/d)*57.3}}
const cv=STAGE.snap(W_*2,H_*2,{turn:sho?0:bot?-.22:-.16,cam});for(const[o,v]of vis)o.visible=v;return cv.toDataURL('image/png')},[x,PX]);
fs.writeFileSync(`${out}/${x.id}.png`,Buffer.from(u.split(',')[1],'base64'));n++}catch(e){console.log(x.id,'ERR',e.message.slice(0,300))}}
console.log(n,'pictures',((Date.now()-t0)/1000).toFixed(0)+'s');await b.close();
