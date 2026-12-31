// own logo: 3D and without 3D
import {open} from './open.mjs';import {execSync} from 'child_process';let n=0;
for(const no3 of [0,1]){const p=await open(412,849,{dpr:1,long:1200,...(no3?{init:()=>{const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return /webgl/.test(t)?null:g.call(this,t,...a)}}}:{})});await p.w(1500);await p.ev(()=>{S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);S.seen.f=S.seen.f8=S.seen.f9=S.seen.fh=1;S.age='18';S.meet.ok=1;$('hint').hidden=true});if(!no3)await p.still();
const draw=async()=>{if(!no3){await p.ev(()=>{if(STAGE.el&&STAGE.el.clientWidth&&!STAGE.view&&FILM.set){FILM.qual=2;const e=STAGE.el;STAGE.size(e.clientWidth*STAGE.q|0,e.clientHeight*STAGE.q|0);FILM.set.all?.(STAGE.R)}}).catch(()=>0);for(let i=0;i<3;i++){await p.step(.35).catch(e=>console.log('step',e.message.slice(0,200)));await p.w(200)}}await p.pic('_uw'+n++)};
await p.ev(()=>storeWorld());await p.w(3500);await draw();let [fc]=await Promise.all([p.waitForEvent('filechooser',{timeout:5000}),p.ev(()=>$('sub').querySelector('[data-sw="up"]').click())]);await fc.setFiles('/tmp/up_logo.png');await p.w(5000);await draw();await p.w(1500);await draw();
console.log(no3,p.errs.length,'errors',p.errs.slice(0,4).join('\n').slice(0,600));await p.shut()}
execSync(`python3 -c "
from PIL import Image
n=${n};s=Image.new('RGB',(n*290,598))
for i in range(n): s.paste(Image.open('pictures/_uw%d.png'%i).convert('RGB').resize((290,598)),(i*290,0))
s.save('pictures/uw.png')"`);
