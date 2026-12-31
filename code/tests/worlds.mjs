// node wv.mjs out person "world v pal|world v pal" [W H scale] [empty=1] : worlds with somebody in them, all light worked out
import {open} from './open.mjs';import {execSync} from 'child_process';
const[,,out,i='9',list,W='330',H='680',dpr='1',empty='']=process.argv;const p=await open(+W,+H,{dpr:+dpr,url:'http://localhost:8123/w.html?i='+i+'&q='+dpr,long:1800});
await p.ev(()=>window.go);let n=0;for(const q of list.split('|')){const[id,v,pal]=q.trim().split(' ');const r=await p.ev(async([id,v,pal,q,empty])=>{const t0=performance.now();FILM.qual=2;STAGE.q=q;const old=window.TU,s=TUNNEL.LOOKS?.some?.(x=>x.id==id)?TUNNEL.make(id):await SCENES.make(id,pal.split(',').map(x=>'#'+x),+v);window.TU=s;const t1=performance.now();FILM.use(s);if(old&&old!=s)old.free?.();const b=document.getElementById('b');STAGE.size(b.clientWidth*q,b.clientHeight*q);if(empty)for(const P of STAGE.cast)P.root.visible=false;adv(.05);s.all?.(STAGE.R);adv(.8);return id+' '+v+' build '+Math.round(t1-t0)+'ms, all '+Math.round(performance.now()-t0)+'ms corners '+['floor','shell','props','soft'].map(k=>s.parts?.[k]?.n||0).join('/')},[id,v,pal,+dpr,empty]).catch(e=>'E '+e.message.slice(0,400));console.log(r);await p.pic('_wv'+n++)}
console.log(p.errs.slice(0,4).join('\n'));await p.shut();execSync(`python3 -c "
from PIL import Image
n=${n};c=min(n,6);r=-(-n//c);im=[Image.open('pictures/_wv%d.png'%i).convert('RGB') for i in range(n)];w,h=im[0].size;s=Image.new('RGB',(c*w,r*h))
for i,m in enumerate(im): s.paste(m,(i%c*w,i//c*h))
s.save('pictures/${out}.png');print(s.size)"`,{stdio:'inherit'});
