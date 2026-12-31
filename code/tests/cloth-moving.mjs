// does the cloth move like cloth? walks and dances, and measures how far it is from the body. pictures one after the other
import {open} from './open.mjs';import {execSync} from 'child_process';const[,,out='mvc',i='4',look='',play='walk',W='300',H='620',n='8',gap='.22']=process.argv;
const p=await open(+W,+H,{dpr:1,url:'http://localhost:8123/w.html?i='+i+'&sc=studio&pal=b9c2cf,d9d4c8,ffffff',long:1800});await p.ev(()=>window.go);
await p.ev(async([look,play])=>{FILM.qual=2;const P=STAGE.cast[0];if(look)P.look(JSON.parse(look));await P.ready;P.play(play,0);adv(.05);TU.all(STAGE.R);adv(1.4)},[look,play]);
for(let k=0;k<+n;k++){const m=await p.ev(g=>{adv(+g,.0166);const P=STAGE.cast[0],o=[];for(const k of['top','bot']){const s=P.W3.S[k]?.s;if(!s)continue;let a=0,b=0,c=0;for(let i=0;i<s.n;i++){const d=Math.hypot(s.x[i*3]-s.S[i*3],s.x[i*3+1]-s.S[i*3+1],s.x[i*3+2]-s.S[i*3+2]);a=Math.max(a,d);if(s.ot[i]>.01){b+=d;c++}}o.push(k+' most '+(a*1000).toFixed(0)+'mm mean '+(b/Math.max(1,c)*1000).toFixed(1)+'mm')}return o.join(', ')},gap);console.log(m);await p.pic('_mv'+k)}
await p.shut();execSync(`python3 -c "
from PIL import Image
n=${n};im=[Image.open('pictures/_mv%d.png'%i).convert('RGB') for i in range(n)];w,h=im[0].size;s=Image.new('RGB',(n*w,h))
for i,m in enumerate(im): s.paste(m,(i*w,0))
s.save('pictures/${out}.png')"`);
