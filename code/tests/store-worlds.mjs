// node sv.mjs out person "store style|store style" : worlds of stores
import {open} from './open.mjs';import {execSync} from 'child_process';
const[,,out,i='9',list,W='330',H='680',dpr='1']=process.argv;const p=await open(+W,+H,{dpr:+dpr,url:'http://localhost:8123/w.html?i='+i+'&q='+dpr,long:1800});
await p.ev(()=>window.go);await p.ev(async()=>{const c=await(await fetch('core.js')).text(),m=c.match(/toHsl=c=>\{.*?\]\}/s)[0];window.toHsl=(0,eval)('('+m.slice(6)+')');});
let n=0;for(const q of list.split('|')){const[id,st]=q.trim().split(' ');const r=await p.ev(async([id,st,q])=>{const t0=performance.now(),s=SHOPS[+id],k=st==null?STOREW.styleOf(s):+st;FILM.qual=2;STAGE.q=q;const old=window.TU,x=STOREW.make({style:k,key:s.id,cv:LOGO.draw(+id),pal:STOREW.pal(s)});window.TU=x;const t1=performance.now();FILM.use(x);if(old&&old!=x)old.free?.();const b=document.getElementById('b');STAGE.size(b.clientWidth*q,b.clientHeight*q);adv(.05);x.all?.(STAGE.R);adv(.8);return s.name+' '+STOREW.NAMES[k]+' build '+Math.round(t1-t0)+'ms corners '+['floor','shell','props','soft'].map(k=>x.parts?.[k]?.n||0).join('/')},[id,st,+dpr]).catch(e=>'E '+e.message.slice(0,500));console.log(r);await p.pic('_sv'+n++)}
await p.shut();execSync(`python3 -c "
from PIL import Image
n=${n};c=min(n,6);r=-(-n//c);im=[Image.open('pictures/_sv%d.png'%i).convert('RGB') for i in range(n)];w,h=im[0].size;s=Image.new('RGB',(c*w,r*h))
for i,m in enumerate(im): s.paste(m,(i%c*w,i//c*h))
s.save('pictures/${out}.png')"`,{stdio:'inherit'});
