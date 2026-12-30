import {open} from './open.mjs';import {execSync} from 'child_process';const C=process.argv.slice(3);const p=await open(412,849,{dpr:2,long:900});await p.w(2500);await p.ev(()=>{S.seen.f=S.seen.f8=1;S.th.t='none';show('you')});await p.w(6000);await p.still();let k=0;for(const c of C){const[e,yaw,turn,z]=c.split(':');await p.ev(([e,y,t,z])=>{STAGE.q=2;const el=STAGE.el;STAGE.size(el.clientWidth*2,el.clientHeight*2);FILM.qual=2;S.th.e=e;const P=STAGE.cast[0];eyesOn(P,S.th);STAGE.zoom(+z||1);P.gaze=0;for(let i=0;i<46;i++){P.yaw=+y+(+t)*Math.sin(i*.16);STAGE.step(.033,i<45)}},[e,yaw,turn,z]).catch(e=>console.log(e.message));await p.pic('ey'+k++)}
console.log(p.errs.length,'errors',p.errs.slice(0,3).join('|').slice(0,600));await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${C.length};s=Image.new('RGB',(n*560,560),'white')
for i in range(n):s.paste(Image.open(f'pictures/ey{i}.png').convert('RGB').crop((132,60,692,620)),(i*560,0))
s.save('pictures/${process.argv[2]}.png')
E`)
