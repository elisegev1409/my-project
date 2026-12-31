// walking in your own world: to the back, around, and to the front again
import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:1,long:1200});await p.w(1200);await p.ev(w=>{S.seen.f=S.seen.f8=S.seen.fh=1;S.seen.of=iso(now);S.move='walk';S.place=w;$('hint').hidden=true;LIST=[];homeT=1;feed()},process.argv[2]||'arena~0');await p.w(6000);await p.still();
const r=await p.ev(()=>{FILM.qual=2;STAGE.q=1;const e=STAGE.el;STAGE.size(e.clientWidth,e.clientHeight);FILM.set.all(STAGE.R);STAGE.step(.03);return [STROLL.P?1:0,STROLL.zb]});console.log(JSON.stringify(r));
let n=0;for(let i=0;i<8;i++){const z=await p.ev(()=>{for(let k=0;k<42;k++)STAGE.step(.033,k<41);return[STROLL.ph,+STROLL.z.toFixed(2),STAGE.cast[0].now]});console.log(JSON.stringify(z));await p.pic('_wk'+n++)}
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(8*250,515))
for i in range(8): s.paste(Image.open('pictures/_wk%d.png'%i).convert('RGB').resize((250,515)),(i*250,0))
s.save('pictures/wk.png')"`);
