// the app on a wide screen: node wide.mjs
import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(1280,800,{dpr:1,long:900});await p.w(3500);await p.ev(()=>{S.seen.f=1;S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);$('hint').hidden=true});let i=0;const J=[['friends','0',11000],['you','0',5000],['world','storePage(SHOPS[0]);0',11000],['battle','shutPage(1);seasonPage();0',4000],['battle','shutPage(1);watchB(BT0()[0]);0',6000],['feed','shutPage(1);sort=4;feed();0',6000]];
for(const[t,js,w]of J){await p.ev(t=>show(t),t);await p.w(800);await p.ev(js);await p.w(w);await p.ev(()=>{FILM.qual=2;STAGE.q=1;STAGE.thrift=0;const e=STAGE.el;if(e&&e.clientWidth&&STAGE.on){STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<8;i++)STAGE.step(.05,i<7)}}).catch(e=>console.log(e.message.slice(0,200)));await p.pic('z'+i++)}
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(3*860,2*540))
for i in range(6):s.paste(Image.open('pictures/z%d.png'%i).convert('RGB').resize((854,534)),((i%3)*860,(i//3)*540))
s.save('pictures/w1.png')"`);
