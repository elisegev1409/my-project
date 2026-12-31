// the new pages of version 8 on a wide screen, with 3D
import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(1280,800,{dpr:1,long:900});await p.w(3500);await p.ev(()=>{S.seen.f=S.seen.f8=1;S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);S.age='18';S.hp=300;$('hint').hidden=true});let i=0;
const J=[['goHome()',9000],['goTo(1)',9000],['sort=2;feed();goTo(1)',10000],['sort=6;feed();goTo(2)',10000],['endSub(1);show("you")',7000],['shoePage()',7000],['endSub(1);storeWorld()',8000],['endSub(1);feelPiece(partsOf(POST(12))[0],POST(12))',8000],['endSub(1);goHome();placePop()',6000],['unpop();show("friends");FV="plans";panF()',12000],['adsPage({what:"store",n:"Haifa Threads"})',8000],['endSub(1);storePage(SHOPS[6])',14000]];
for(const[js,w]of J){await p.ev(js+';0').catch(e=>console.log(js,e.message.slice(0,200)));await p.w(w);await p.ev(()=>{FILM.qual=2;STAGE.q=1;STAGE.thrift=0;const e=STAGE.el;if(e&&e.clientWidth&&STAGE.on){STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<8;i++)STAGE.step(.05,i<7)}}).catch(e=>console.log(e.message.slice(0,200)));await p.pic('z'+i++)}
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(4*644,3*404))
for i in range(12):s.paste(Image.open('pictures/z%d.png'%i).convert('RGB').resize((640,400)),((i%4)*644,(i//4)*404))
s.save('pictures/w1.png')"`);
