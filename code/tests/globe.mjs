import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:2,long:900});await p.w(3000);await p.ev(()=>{show('world')});await p.w(5000);const J=process.argv.slice(3);let i=0;for(const j of J){const r=await p.ev(j).catch(e=>'ERR '+e.message.slice(0,400));if(typeof r=='string')console.log(r);await p.w(2500);await p.ev(()=>{FILM.qual=2;STAGE.q=2;const e=STAGE.el;STAGE.size(e.clientWidth*2,e.clientHeight*2);for(let i=0;i<10;i++)STAGE.step(.05,i<9)});await p.pic('gl'+i++)}
console.log(p.errs.length,'errors',p.errs.slice(0,3).join('|').slice(0,900));await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${J.length};s=Image.new('RGB',(n*830,1200),'white')
for i in range(n):s.paste(Image.open(f'pictures/gl{i}.png').convert('RGB').crop((0,100,824,1300)),(i*830,0))
s.save('pictures/${process.argv[2]}.png')
E`)
