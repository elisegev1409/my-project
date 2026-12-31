// the still pictures of every world: for phones without 3D, for the short moment before a world is ready, and to choose from
import {open} from '../../tests/open.mjs';import {execSync} from 'child_process';
const only=process.argv[2]?.split(',');const W=420,H=1176/1.5|0;const p=await open(420,784,{dpr:1.5,url:'http://localhost:8123/w.html?i=9&q=1.5&box=.1607,.4786',long:1800});await p.ev(()=>window.go);
const PAL={dunes:['#ff6a5a','#3d8bff','#ffd447'],pool:['#ff5fa8','#2fd8ff','#ffd447'],crystals:['#8a5cff','#35e0ff','#ff5fa8'],paper:['#ff7a4d','#8a5cff','#ffd447'],studio:['#ff6a8a','#5b6cff','#ffd447'],club:['#ff5fa8','#5b6cff','#ffd447'],arena:['#ff3d5a','#2f6bff','#ffd447'],alley:['#ff3d8a','#35e0ff','#ffd447'],court:['#ff6a2b','#2f6bff','#ffd447'],vault:['#ff2e63','#2fd8ff','#ffffff'],arches:['#ff8fa8','#8fb4ff','#ffd447'],balloons:['#ff8fc0','#ffd1e6','#ffd447'],flowers:['#ff6fa6','#c58bff','#ffd9e6'],vanity:['#ff5f9e','#b98bff','#ffe0b8']},VV={dunes:0,pool:0};
const T=await p.ev(()=>Object.keys(TUNNEL.LOOKS));
for(const id of[...Object.keys(PAL),...T]){if(only&&!only.includes(id))continue;const r=await p.ev(async([id,pal,v])=>{FILM.qual=2;STAGE.q=1.5;const old=window.TU,s=pal?await SCENES.make(id,pal,v):window.TT??=TUNNEL.make();window.TU=s;FILM.use(s);if(!pal)s.theme(TUNNEL.LOOKS[id],1);if(old&&old!=s&&old!=window.TT)old.free?.();const b=document.getElementById('b');STAGE.size(b.clientWidth*1.5,b.clientHeight*1.5);adv(.05);for(const P of STAGE.cast)P.root.position.y=-60;s.all?.(STAGE.R);adv(1.2);for(const P of STAGE.cast)P.root.position.y=-60;STAGE.render();return id+' '+(s.baked!==false)},[id,PAL[id],VV[id]||0]).catch(e=>'E '+e.message.slice(0,300));console.log(r);await p.pic('st_'+id)}
await p.shut();execSync(`python3 -c "
from PIL import Image;import glob,os
for f in glob.glob('pictures/st_*.png'):
    n=os.path.basename(f)[3:-4];im=Image.open(f).convert('RGB').resize((420,784),Image.LANCZOS);im.save('../app/pics/w_%s.webp'%n,quality=74,method=6)
fs=sorted(glob.glob('pictures/st_*.png'));s=Image.new('RGB',(11*180,336*-(-len(fs)//11)))
for i,f in enumerate(fs): s.paste(Image.open(f).convert('RGB').resize((180,336)),(i%11*180,i//11*336))
s.save('pictures/stills.png');print(len(fs),sum(os.path.getsize(x) for x in glob.glob('../app/pics/w_*.webp'))//1024,'KB')"`,{stdio:'inherit'});
