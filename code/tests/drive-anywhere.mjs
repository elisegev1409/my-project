// drive or walk in any city and take pictures on the way. node dr7.mjs out "city:car|walk:hour" ...
import {open} from './open.mjs';import {execSync} from 'child_process';const J=process.argv.slice(3);const p=await open(412,849,{dpr:1,long:900});await p.w(2000);await p.ev(()=>{S.seen.f=S.seen.f8=1;show('world')});await p.w(2500);let k=0;for(const j of J){const[c,m,h]=j.split(':');console.log(await p.ev(async([c,m,h])=>{const i=CITY.findIndex(x=>x[0]==c);const n=i>=0?i:XCITY.find(q=>CITY[q][0]==c);if(h)W3.hour=+h;const t=performance.now();await goCity(n);const a=Math.round(performance.now()-t);for(let q=0;q<100&&(W3.ci!=n||$('v-world').querySelector('.mist'));q++)await wait(100);strayGo(m=='car');await wait(300);return c+' '+a+' ms, '+(WM.rt?`way ${Math.round(WM.rt.L)} m, ${Math.round(WM.rt.time)} s, ${WM.rt.S.length} turns: `+WM.rt.S.slice(0,6).map(q=>q.k+' '+(q.n||'-')).join(', '):'no way')},[c,m,h]).catch(e=>'ERR '+e.message.slice(0,400)));
 for(const s of[.12,.5]){await p.ev(async s=>{const t=W3.trip;if(t)W3.jump(t.r.L*s);await wait(1200);const c=W3.data;c?.work(c.q.x,c.q.z,900);STAGE.q=1;STAGE.thrift=0;const e=STAGE.el;STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<12;i++)STAGE.step(.05,i<11)},s).catch(e=>console.log(e.message.slice(0,300)));await p.pic('dr'+k++)}await p.ev(()=>{W3.endGo();navOff()})}
console.log(p.errs.length,'errors',p.errs.slice(0,4).join('\n').slice(0,900));await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${J.length*2};s=Image.new('RGB',(n*416,849),'white')
for i in range(n):s.paste(Image.open(f'pictures/dr{i}.png').convert('RGB'),(i*416,0))
s.save('pictures/${process.argv[2]}.png')
E`)
