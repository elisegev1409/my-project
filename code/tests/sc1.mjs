import {open} from './ap.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:1,long:1200});await p.w(2500);await p.ev(()=>{window.load1=u=>new Promise((o,n)=>{const i=new Image;i.onload=()=>{const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;c.getContext('2d',{willReadFrequently:true}).drawImage(i,0,0);o(c)};i.onerror=n;i.src=u})});
const J=(process.argv[2]||'mh01-gray:5,mj07-red:9').split(',').map(x=>x.split(':')).map(a=>[a[0],+a[1]]);let n=0;await p.ev(()=>{show('you')});await p.w(1500);await p.ev(()=>{const d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;z-index:999;overflow:hidden';document.body.append(d)});await p.still();
for(const[f,b]of J){const r=await p.ev(async([f,b])=>{await SCAN.load();const A=await SCAN.find(await load1('_t/'+f+'_main.jpg')),B=await SCAN.find(await load1('_t/'+f+'_back.jpg')).catch(e=>null);const P=await STAGE.load(b,'t');P.shape({});P.hair(null);P.clear();P.look(null);onStage($('zz'),'garden',[.05,.93],[P],{c:['#3d8bff','#ff5fc4','#8a5cff']});if(A){SCAN.wear(P,A,B,B?2:1);P.look({scan:1})}P.play('idle',0);return [A&&Object.keys(A).join(),B&&1,JSON.stringify(A&&SCAN.facts(A))].join(' | ')},[f,b]).catch(e=>'ERR '+e.message.slice(0,300));console.log(f,r);await p.ev(()=>{FILM.qual=2;STAGE.q=1});for(const y of[-.35,Math.PI*.9]){await p.ev(y=>{STAGE.cast[0].yaw=y;STAGE.cast[0].face0=0},y);await p.step(.6);await p.pic('v'+n++)}}
await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${n};s=Image.new('RGB',(n*300,617),'white')
for i in range(n):s.paste(Image.open(f'/home/claude/work/v6/s/v{i}.png').convert('RGB').resize((298,617)),(i*300,0))
s.save('/home/claude/work/v6/s/sc1.png')
E`);
