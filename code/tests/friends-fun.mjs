// what happens at the beach, in real time, with full pictures at given moments. node fun.mjs out "js" "t1,t2,.."   env TAB, READY
import {open} from './open.mjs';import {execSync} from 'child_process';const[,,out,js,ts]=process.argv;const W=+(process.env.W||412),H=+(process.env.H||849),DPR=+(process.env.DPR||1);const p=await open(W,H,{dpr:DPR,long:900});await p.w(2500);await p.ev(()=>{S.seen.f=S.seen.f8=1;S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);show('friends')});for(let i=0;i<90;i++){await p.w(1000);if(await p.ev(()=>PZ.p.length>2&&!document.querySelector('.pzw')))break}
await p.still();await p.sim();await p.w(800);await p.ev('void('+js+')').catch(e=>console.log('ERR',e.message.slice(0,500)));const t0=Date.now();let k=0;const T=ts.split(',').map(Number);for(const x of T){const d=x*1000-(Date.now()-t0);if(d>0)await p.w(d);await p.ev(()=>{window.__pause=1;const e=STAGE.el;STAGE.size(e.clientWidth*devicePixelRatio,e.clientHeight*devicePixelRatio);STAGE.render()}).catch(e=>console.log('ERR',e.message.slice(0,300)));await p.pic('tw'+k++);await p.ev(()=>{window.__pause=0});if(process.env.EACH)await p.ev(process.env.EACH)}
console.log(p.errs.length,'errors',p.errs.slice(0,4).join('\n').slice(0,1500));await p.shut();const c=process.env.CROP?process.env.CROP.split(',').map(v=>v*DPR).join(','):`0,0,${W*DPR},${Math.round(H*.56*DPR)}`;execSync(`python3 - <<'E'
from PIL import Image
n=${T.length};b=tuple(map(int,'${c}'.split(',')));w,h=b[2]-b[0],b[3]-b[1];r=min(n,${process.env.ROW||6});s=Image.new('RGB',(r*(w+3),((n+r-1)//r)*(h+3)),'white')
for i in range(n):s.paste(Image.open(f'pictures/tw{i}.png').convert('RGB').crop(b),((i%r)*(w+3),(i//r)*(h+3)))
s.save('pictures/${out}.png')
E`)
