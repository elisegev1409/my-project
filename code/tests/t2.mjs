// several variants side by side: node t2.mjs out "query" sec js1 js2 ...
import {open} from './ap.mjs';import {execSync} from 'child_process';const[,,n,q,s,...J]=process.argv;const p=await open(412,849,{dpr:1,url:'http://localhost:8126/w.html?'+q,long:1800});await p.ev(()=>window.go).catch(e=>console.log('ERR',e.message.slice(0,1500)));await p.ev(s=>adv(s),+s).catch(e=>console.log(e.message.slice(0,1500)));let i=0;for(const j of J){const r=await p.ev(j).catch(e=>e.message.slice(0,600));if(r!=null&&typeof r!='object')console.log(i,r);await p.ev(()=>STAGE.step(.03)).catch(e=>console.log(e.message.slice(0,900)));await p.pic('v'+i);i++}
await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${J.length};s=Image.new('RGB',(n*416,849),'white')
for i in range(n):s.paste(Image.open(f'/home/claude/work/v6/s/v{i}.png').convert('RGB'),(i*416,0))
s.save('/home/claude/work/v6/s/${n}.png')
E`);
