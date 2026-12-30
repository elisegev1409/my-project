// every tab in the new look. node tabs.mjs out "tab|js" "tab|js" ...
import {open} from './open.mjs';import {execSync} from 'child_process';const[,,out,...J]=process.argv;const p=await open(+(process.env.W||412),+(process.env.H||849),{dpr:1,long:900});await p.w(3500);await p.ev(()=>{S.seen.f=S.seen.f8=1;S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);$('hint').hidden=true;window.HQ=()=>{if(typeof FILM!='undefined')FILM.qual=2;STAGE.q=1;STAGE.thrift=0}});let i=0;
for(const j of J){const[t,js,w]=j.split('|');if(t)await p.ev(t=>show(t),t);await p.w(1200);if(js){const r=await p.ev(js).catch(e=>'ERR '+e.message.slice(0,300));if(typeof r=='string')console.log(r)}await p.w(+(w||4500));await p.ev(()=>{HQ();const e=STAGE.el;if(e&&e.clientWidth&&STAGE.on){STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<14;i++)STAGE.step(.05,i<13)}}).catch(e=>console.log('step',e.message.slice(0,300)));await p.pic('v'+i++)}
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${J.length};s=Image.new('RGB',(n*416,849),'white')
for i in range(n):s.paste(Image.open(f'pictures/v{i}.png').convert('RGB'),(i*416,0))
s.save('pictures/${out}.png')
E`);
