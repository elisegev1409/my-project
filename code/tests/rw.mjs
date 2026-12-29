// real clothes on bodies: node rw.mjs out "body:top:bottom[:turn]" ...
import {open} from './ap.mjs';import {execSync} from 'child_process';const[,,out,...J]=process.argv;const p=await open(300,560,{dpr:1,url:'http://localhost:8126/w.html?i=6&th=ocean&box=.06,.92',long:1200});await p.ev(()=>window.go);let n=0;
for(const j of J){const[b,t,o,y]=j.split(':');const r=await p.ev(async([b,t,o,y])=>{const P=await STAGE.load(+b);STAGE.put(P);P.clear();P.shape({});P.hair(null);const L={};if(t)L.top={real:t};if(o)L.bot={real:o};P.look(await REAL.spec(L));P.play('idle',0);P.yaw=+(y||0);STAGE.P0.face=0;P.root.rotation.y=+(y||0);STAGE.mode='turn';for(let i=0;i<8;i++)STAGE.step(.05,i<7)},[b,t,o,y]).catch(e=>'ERR '+e.message.slice(0,500));if(r)console.log(j,r);await p.pic('v'+n++)}
await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${J.length};c=min(n,8);r=(n+c-1)//c;s=Image.new('RGB',(c*230,r*430),'white')
for i in range(n):s.paste(Image.open(f'/home/claude/work/v6/s/v{i}.png').convert('RGB').crop((35,0,265,430+90)).resize((228,516)).crop((0,40,228,470)),((i%c)*230,(i//c)*430))
s.save('/home/claude/work/v6/s/${out}.png')
E`);
