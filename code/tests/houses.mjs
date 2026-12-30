// one of the places in the feed's own camera. node sc.mjs out place body "clip:t" W H pal
import {open} from './open.mjs';const[,,out,pl,id='8',cl='v_hip:1',W='412',H='849',pal='#ff5fa8,#7b5cff,#ffd447']=process.argv;
const p=await open(+W,+H,{dpr:1,url:`http://localhost:8123/w.html?i=${id}&box=.262,.702`,long:1500});
const J=(await p.ev(async([js])=>{try{await window.go;const l=eval(js),s=STREET.make(l.h,{at:0});window.SH=s;FILM.use(s);STAGE.mode='free';const P=STAGE.cast[0];STAGE.step(.01);s.all(STAGE.R);for(let k=0;k<300&&!P.has('v_hip');k++)await new Promise(r=>setTimeout(r,50));P.pose({v:'hip'},.01);let n=0;s.scene.traverse(x=>{if(x.isMesh&&x.geometry.index)n+=x.geometry.attributes.position.count});return [l.h.length,n,JSON.stringify(s.cnt),s.parts?.floor?.n]}catch(e){return ['ERR '+e.message+' '+e.stack.slice(0,700)]}},[pl]));console.log(J.join(' '));
import {execSync} from 'child_process';
for(let i=0;i<J[0];i++){await p.ev(i=>{const s=SH;s.pos.x=s.items[i];s.pos.d=[0,11.8,12.4,13.4,14.6,15.6][window.LV||3];STAGE.cast[0].root.position.set(s.pos.x-1.0,0,4.6);for(let k=0;k<6;k++)STAGE.step(.1,k<5)},i);await p.pic('h'+i)}await p.shut();
execSync(`python3 - <<'E'
from PIL import Image
n=${J[0]};s=Image.new('RGB',(n*416,849),'white')
for i in range(n):s.paste(Image.open(f'pictures/h{i}.png').convert('RGB'),(i*416,0))
s.save('pictures/${out}.png')
E`);