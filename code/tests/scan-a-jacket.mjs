// a photo of somebody in their clothes becomes clothes on your character
import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:1,long:1200});await p.w(1500);await p.ev(()=>{S.seen.f=S.seen.f8=S.seen.fh=1;S.seen.mine=1;S.seen.of=iso(now);$('hint').hidden=true});
let n=0;const shot=async()=>{await p.ev(()=>{if(STAGE.el?.clientWidth&&FILM.set){FILM.qual=2;STAGE.q=1;const e=STAGE.el;STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<14;i++)STAGE.step(.04,i<13)}}).catch(e=>console.log(e.message.slice(0,200)));await p.pic('_sc'+n++)};
await p.ev(()=>tool('clothes'));await p.w(3000);await shot();await p.ev(()=>toolClick({dataset:{t:'sample'},closest:()=>null}).catch?.(e=>console.log(e))).catch(()=>0);
const btn=async t=>{const r=await p.ev(t=>{const b=[...document.querySelectorAll('#yp button,#yc button')].find(b=>b.textContent.includes(t));if(!b)return[...document.querySelectorAll('#yc button')].map(b=>b.textContent.trim().slice(0,24)).join(' | ');b.click();return'ok '+t},t);console.log(r);return r};
for(const t of(process.argv[2]||'Try an example').split('|')){await btn(t);await p.w(+(process.argv[3]||9000));await shot()}
console.log(p.errs.length,'errors',await p.ev(()=>JSON.stringify({look:Object.keys(S.look||{}),scan:S.look?.scan,step:TF?.step})));await p.shut();execSync(`python3 -c "
from PIL import Image
n=${n};s=Image.new('RGB',(n*412,849))
for i in range(n): s.paste(Image.open('pictures/_sc%d.png'%i).convert('RGB'),(i*412,0))
s.save('pictures/sct.png')"`);
