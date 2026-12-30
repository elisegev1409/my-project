// a whole battle over three days: start, fight, count, the next day, and the end. looks for errors and shows every step
import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(+(process.env.W||412),+(process.env.H||849),{dpr:1,long:900,url:process.env.URL});await p.w(1500);await p.ev(()=>{S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);S.seen.f=S.seen.f8=1;$('hint').hidden=true});await p.still();await p.sim();let i=0;
const st=()=>p.ev(()=>JSON.stringify({on:B?.on,rd:B?.rd,rs:B?.rs,sc:B?.sc,me:B?.me,op:B?.op,busy:B?.busy,hp:S.hp,won:S.won,lost:S.lost,pts:S.pts,bt:S.bt&&{rd:S.bt.rd,on:S.bt.on,done:S.bt.done},log:B?.log?.slice(0,2),vis:[...document.querySelectorAll('#v-battle button')].filter(b=>b.offsetParent).map(b=>b.id||b.textContent.trim().slice(0,16))}));
await p.ev(()=>{S.bt=null;show('battle')});await p.w(6000);console.log('open',await st());await p.pic('b'+i++);
for(let r=0;r<3;r++){await p.ev(()=>$('b-start').click());await p.w(9000);if(r==0){await p.ev(()=>document.querySelector('[data-skip],#show button')?.click())}await p.w(1500);console.log('fight',r+1,(await st()).slice(0,200));if(r==0)await p.pic('b'+i++);
 // run the round to its end
 await p.ev(()=>{if(B.on==1)B.t=D-.5});await p.w(6000);console.log('end of round',r+1,await st());await p.pic('b'+i++);
 if(r<2){await p.ev(()=>{$('b-tom').click()});await p.w(2500);await p.ev(()=>{const b=document.querySelector('#b-fit button:last-child');b?.click()});await p.w(900);console.log('day',r+2,await st());await p.pic('b'+i++)}}
await p.w(3500);await p.pic('b'+i++);await p.ev(()=>{document.getElementById('stp')?.click()});await p.w(800);await p.ev(()=>$('b-next')?.click());await p.w(5000);console.log('next battle',await st());await p.pic('b'+i++);
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 -c "
from PIL import Image
n=${i};s=Image.new('RGB',(n*290,600),'white')
for i in range(n):
    im=Image.open('pictures/b%d.png'%i).convert('RGB');s.paste(im.resize((286,int(im.height*286/im.width))),(i*290,0))
s.save('pictures/bat3.png')"`);
