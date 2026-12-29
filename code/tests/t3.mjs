// close look at one or more people: node t3.mjs out "ids" theme "js" zoomBox
import {open} from './ap.mjs';import {execSync} from 'child_process';const[,,n,ids,th,js='1',box='-.95,1.02']=process.argv;const L=ids.split(',');let k=0;const p=await open(620,900,{dpr:1,url:'http://localhost:8126/w.html?i='+L[0]+'&th='+th+'&box='+box,long:1800});await p.ev(()=>window.go).catch(e=>console.log('ERR',e.message.slice(0,900)));for(const i of L){await p.ev(async([i,js])=>{const P=await STAGE.load(+i);P.clear();P.look(null);P.play('idle',0);STAGE.put(P);await P.sharp();await eval('(async(P)=>{'+js+'})')(P)},[i,js]).catch(e=>console.log(e.message.slice(0,600)));await p.ev(()=>adv(1.2));await p.pic('v'+k++)}await p.shut();
execSync(`python3 - <<'E'
from PIL import Image
n=${L.length};s=Image.new('RGB',(n*624,900),'white')
for i in range(n):s.paste(Image.open(f'/home/claude/work/v6/s/v{i}.png').convert('RGB'),(i*624,0))
s.save('/home/claude/work/v6/s/${n}.png')
E`);
