// node pg.mjs out "js|js|js" [wait] : several pages of the app next to each other
import {open} from './open.mjs';import {execSync} from 'child_process';const[,,out,js,w='3500']=process.argv,L=js.split('||');const p=await open(+(process.env.W||412),+(process.env.H||849),{dpr:+(process.env.D||1),long:1200});
await p.w(1500);await p.ev(()=>{S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);S.seen.f=S.seen.f8=S.seen.f9=S.seen.fh=1;S.age='18';S.meet.ok=1;$('hint').hidden=true});await p.still();let n=0;
for(const j of L){const r=await p.ev(`(async()=>{${j}\n})()`).catch(e=>'ERR '+e.message.slice(0,500));if(r!=null)console.log(typeof r=='string'?r:JSON.stringify(r));await p.w(+w);await p.ev(()=>{if(STAGE.el&&STAGE.el.clientWidth&&!STAGE.view&&FILM.set){FILM.qual=2;const e=STAGE.el;STAGE.size(e.clientWidth*STAGE.q|0,e.clientHeight*STAGE.q|0);FILM.set.all?.(STAGE.R)}}).catch(()=>0);for(let i=0;i<3;i++){await p.step(.35).catch(e=>console.log('step',e.message.slice(0,200)));await p.w(200)}await p.pic('_pg'+n++)}
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 -c "
from PIL import Image
n=${n};im=[Image.open('pictures/_pg%d.png'%i).convert('RGB') for i in range(n)];w,h=im[0].size;s=Image.new('RGB',(n*w,h))
for i,m in enumerate(im): s.paste(m,(i*w,0))
s.save('pictures/${out}.png')"`);
