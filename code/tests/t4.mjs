// the same person at several moments: node t4.mjs out id theme box "js" t1,t2,...
import {open} from './ap.mjs';import {execSync} from 'child_process';const[,,n,id,th,box='.12,.80',js='1',ts='1,2,2,3,3,4']=process.argv;const TS=ts.split(',').map(Number);const p=await open(330,700,{dpr:1,url:'http://localhost:8126/w.html?i='+id+'&th='+th+'&box='+box,long:1800});await p.ev(()=>window.go).catch(e=>console.log('ERR',e.message.slice(0,900)));await p.w(2500);await p.ev(async js=>{const P=STAGE.cast[0];await eval('(async(P)=>{'+js+'})')(P)},js).catch(e=>console.log(e.message.slice(0,900)));let k=0;for(const t of TS){await p.ev(t=>adv(t,.05),t).catch(e=>console.log(e.message.slice(0,900)));await p.pic('v'+k++)}console.log(await p.ev(()=>JSON.stringify(STAGE.cast.map(P=>[P.now,Object.keys(P).length]))));await p.shut();
execSync(`python3 - <<'E'
from PIL import Image
n=${TS.length};s=Image.new('RGB',(n*334,700),'white')
for i in range(n):s.paste(Image.open(f'/home/claude/work/v6/s/v{i}.png').convert('RGB'),(i*334,0))
s.save('/home/claude/work/v6/s/${n}.png')
E`);
