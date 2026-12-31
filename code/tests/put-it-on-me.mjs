// put it on me and back, from a real photo ad
import {open} from './open.mjs';import {execSync} from 'child_process';let n=0;
const p=await open(412,849,{dpr:1,long:1200});await p.w(1500);await p.ev(()=>{S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);S.seen.f=S.seen.f8=S.seen.f9=S.seen.fh=1;S.age='18';S.meet.ok=1;$('hint').hidden=true});await p.still();
const draw=async()=>{await p.ev(()=>{if(STAGE.el&&STAGE.el.clientWidth&&!STAGE.view&&FILM.set){FILM.qual=2;const e=STAGE.el;STAGE.size(e.clientWidth*STAGE.q|0,e.clientHeight*STAGE.q|0);FILM.set.all?.(STAGE.R)}}).catch(()=>0);for(let i=0;i<4;i++){await p.step(.35).catch(e=>console.log('step',e.message.slice(0,200)));await p.w(200)}await p.pic('_up'+n++)};
await p.ev(()=>adsPage());await p.w(2500);let [fc]=await Promise.all([p.waitForEvent('filechooser',{timeout:5000}),p.ev(()=>$('sub').querySelector('[data-a="real"]').click())]);await fc.setFiles('/tmp/up_ad.webm');for(let i=0;i<14;i++){await p.w(1000);if(await p.ev(()=>$('pop').hidden))break}
await p.ev(()=>{$('sub').querySelector('[data-a="go"]').click()});await p.w(4500);await draw();const bt=()=>p.ev(()=>[...cards.get(fcur).querySelectorAll('.act button,.act a')].map(b=>b.innerText.trim()+'='+(b.dataset.a||'')).join(' | '));console.log(await bt());
await p.ev(()=>[...cards.get(fcur).querySelectorAll('.act button')].find(b=>/Put it on me/.test(b.innerText)).click());await p.w(5000);await draw();console.log(await bt());
await p.ev(()=>[...cards.get(fcur).querySelectorAll('.act button')][0].click());await p.w(3500);await draw();console.log(await bt());
await p.ev(()=>[...cards.get(fcur).querySelectorAll('.act button')].find(b=>/Feel/.test(b.innerText)).click());await p.w(3500);await draw();
// away and back
await p.ev(()=>{endSub(1);show('world')});await p.w(2500);await p.ev(()=>{show('feed')});await p.w(3500);await draw();console.log(await p.ev(()=>JSON.stringify([tab,sort,fcur,document.querySelectorAll('video').length,[...document.querySelectorAll('video')].map(v=>v.paused)])));
console.log(p.errs.length,'errors',p.errs.slice(0,4).join('\n').slice(0,900));await p.shut();
execSync(`python3 -c "
from PIL import Image
n=${n};s=Image.new('RGB',(n*330,680))
for i in range(n): s.paste(Image.open('pictures/_up%d.png'%i).convert('RGB').resize((330,680)),(i*330,0))
s.save('pictures/upp.png')"`);
