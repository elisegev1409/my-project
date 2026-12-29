// a strip of pictures of a movement. node mv.mjs out body file "clip:from:to:n" ...   env YAW, BOX, W, H, JS (runs before), LOOK
import {open} from './open.mjs';import {execSync} from 'child_process';
const[,,out,i,file,...C]=process.argv;const W=+(process.env.W||260),H=+(process.env.H||430);const p=await open(W,H,{dpr:1,url:`http://localhost:8123/w.html?i=${i}&box=${process.env.BOX||'.16,.62'}&th=${process.env.TH||'violet'}`,long:1500});
await p.ev(()=>window.go).catch(e=>console.log('ERR',e.message.slice(0,1500)));await p.ev(async f=>{for(const x of f.split(','))if(x!='-')await STAGE.more(x)},file).catch(e=>console.log('ERR',e.message));if(process.env.JS)await p.ev(process.env.JS).catch(e=>console.log('JS',e.message.slice(0,600)));let k=0;const rows=[];
for(const c of C){const[n,a,b,m]=c.split(':');const N=+(m||8);rows.push([n,N]);for(let q=0;q<N;q++){const t=+a+(+b-a)*(N>1?q/(N-1):0);await p.ev(([n,t,y])=>{const P=STAGE.cast[0];P.gaze=0;P.pose(null);if(P.pc)P.pc.w=0;P.play('breathe',0,1);P.play(n,0,t);P.face0=y;STAGE.step(.001)},[n,t,+(process.env.YAW||0)]).catch(e=>console.log('step',e.message.slice(0,500)));await p.pic('z'+k++)}}
await p.shut();execSync(`python3 - <<'E'
from PIL import Image,ImageDraw
rows=${JSON.stringify(rows)};W,H=${W},${H};n=max(r[1] for r in rows);s=Image.new('RGB',(n*(W+2),len(rows)*(H+2)),'white');k=0
for y,(nm,m) in enumerate(rows):
    for x in range(m):s.paste(Image.open(f'pictures/z{k}.png').convert('RGB'),(x*(W+2),y*(H+2)));k+=1
    ImageDraw.Draw(s).text((6,y*(H+2)+4),nm,fill='white')
s.save('pictures/${out}.png')
E`);
