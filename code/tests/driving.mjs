// waits at a red light: node dr2.mjs
import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:1,long:900});await p.w(2500);await p.ev(()=>{S.seen.f=S.seen.f8=1;$('hint').hidden=true;S.cars=[{id:'x',n:'My car',t:'suv',c:'#ff5a1f',c2:'#111418',f:'metal',ok:1}];S.car='x';S.drv={see:1,voice:0,view:'behind'};WGO={ci:0,pan:'now'};show('world')});for(let i=0;i<80;i++){await p.w(400);if(await p.ev(()=>W3.ci==0&&!$('v-world').querySelector('.mist')))break}
await p.ev(async()=>{const r=W3.route(-520,520,1130,60,true);window.RT=r;await goThere({x:1130,y:60,name:'Azrieli towers'},true,r)});await p.w(2500);await p.still();let red=0;const t0=Date.now();for(let k=0;k<400&&Date.now()-t0<200000;k++){await p.ev(()=>{const e=STAGE.el;STAGE.size(60,120);for(let i=0;i<8;i++)STAGE.step(.05,true)});red=await p.ev(()=>[!$('n-red').hidden,$('n-red').textContent,W3.trip?.v,Math.round(W3.trip?.s||0)]);if(red[0]&&red[2]<.4)break;await p.w(20)}console.log('red',JSON.stringify(red));
await p.ev(()=>{FILM.qual=2;STAGE.q=1;STAGE.thrift=0;const e=STAGE.el;STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<3;i++)STAGE.step(.03,i<2)});await p.pic('d0');for(const[i,v]of['above','film','front'].entries()){await p.ev(v=>{W3.trip.view=v;const e=STAGE.el;for(let i=0;i<50;i++)STAGE.step(.04,true);STAGE.size(e.clientWidth,e.clientHeight);STAGE.step(.03)},v);await p.pic('d'+(i+1))}
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(4*416,849))
for i in range(4):s.paste(Image.open('pictures/d%d.png'%i).convert('RGB'),(i*416,0))
s.save('pictures/w1.png')"`);
