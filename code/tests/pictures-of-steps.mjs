// runs pieces of js from a file, one picture after each. node js1.mjs out file.js   (pieces are split by a line with ---)
import {open} from './open.mjs';import {execSync} from 'child_process';import fs from 'fs';const[,,out,f]=process.argv;const J=fs.readFileSync(f,'utf8').split(/\n---\n/);const W=+(process.env.W||412),H=+(process.env.H||849);const p=await open(W,H,{dpr:1,long:900});await p.w(3500);await p.ev(()=>{S.seen.f=S.seen.f8=1;S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);$('hint').hidden=true;window.HQ=()=>{if(typeof FILM!='undefined')FILM.qual=2;STAGE.q=1;STAGE.thrift=0}});let i=0;
for(const j of J){const m=j.match(/^\/\/ *(\d+)/),w=m?+m[1]:4000;const r=await p.ev(`(async()=>{${j}\n})()`).catch(e=>'ERR '+e.message.slice(0,400));if(r!==undefined)console.log(r);await p.w(w);await p.ev(()=>{HQ();const e=STAGE.el;if(e&&e.clientWidth&&STAGE.on){STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<14;i++)STAGE.step(.05,i<13)}}).catch(e=>console.log('step',e.message.slice(0,300)));await p.pic('j'+i++)}
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${J.length};s=Image.new('RGB',(n*(${W}+4),${H}),'white')
for i in range(n):s.paste(Image.open(f'pictures/j{i}.png').convert('RGB'),(i*(${W}+4),0))
s.save('pictures/${out}.png')
E`);
