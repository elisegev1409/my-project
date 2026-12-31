import {open} from './open.mjs';import {execSync} from 'child_process';let n=0;
const p=await open(412,849,{dpr:1,long:1200});await p.w(1500);await p.ev(()=>{S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);S.seen.f=S.seen.f8=S.seen.f9=S.seen.fh=1;S.age='18';S.meet.ok=1;$('hint').hidden=true});await p.still();
const st=()=>p.ev(()=>({tab,sort,cur:fcur,sub:$('sub').hidden?0:$('sub').querySelector('h1')?.textContent,pop:$('pop').hidden?0:$('pop').innerText.slice(0,260).replace(/\n+/g,' / '),toast:$('toast')?.innerText||'',media:S.ads[0]?.media,ads:S.ads.length}));
const draw=async()=>{await p.ev(()=>{if(STAGE.el&&STAGE.el.clientWidth&&!STAGE.view&&FILM.set){FILM.qual=2;const e=STAGE.el;STAGE.size(e.clientWidth*STAGE.q|0,e.clientHeight*STAGE.q|0);FILM.set.all?.(STAGE.R)}}).catch(()=>0);for(let i=0;i<3;i++){await p.step(.35).catch(e=>console.log('step',e.message.slice(0,200)));await p.w(200)}await p.pic('_ua'+n++)};
for(const f of ['/tmp/up_ph.jpg','/tmp/up_ad.webm']){await p.ev(()=>adsPage());await p.w(2500);let [fc]=await Promise.all([p.waitForEvent('filechooser',{timeout:5000}),p.ev(()=>$('sub').querySelector('[data-a="real"]').click())]);await fc.setFiles(f);await p.w(2500);await p.pic('_ua'+n++);console.log(f,JSON.stringify(await st()));for(let i=0;i<14;i++){await p.w(1500);const s=await st();if(i%4==3)console.log(JSON.stringify(s).slice(0,300));if(!s.pop)break}await draw();
 // if the check wants something from the person: say it
 const b=await p.ev(()=>[...$('pop').querySelectorAll('button')].map(b=>(b.dataset.x||'')+':'+b.textContent.trim().slice(0,40)));if(await p.ev(()=>!$('pop').hidden))console.log('waiting',JSON.stringify(b));await p.ev(()=>unpop());
 console.log(JSON.stringify(await p.ev(()=>[...$('sub').querySelectorAll('[data-a="real"]')].map(b=>b.innerText.replace(/\n/g,' / ')))));
 await p.ev(()=>{const e=$('sub').querySelector('#a-u');if(e)e.value='https://example.com/jacket';$('sub').querySelector('[data-a="go"]').click()});await p.w(4500);console.log(JSON.stringify(await st()));await draw();await p.w(1500);await draw()}
console.log(p.errs.length,'errors',p.errs.slice(0,4).join('\n').slice(0,900));await p.shut();
execSync(`python3 -c "
from PIL import Image
n=${n};s=Image.new('RGB',(n*260,536))
for i in range(n): s.paste(Image.open('pictures/_ua%d.png'%i).convert('RGB').resize((260,536)),(i*260,0))
s.save('pictures/ua.png')"`);
