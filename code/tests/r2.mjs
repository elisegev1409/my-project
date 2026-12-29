// several versions of a built place next to each other: node r2.mjs out w h "js set" ...
import {open} from './ap.mjs';import {execSync} from 'child_process';const[,,out,w,h,...J]=process.argv;const p=await open(+w,+h,{dpr:1,url:'http://localhost:8126/w.html?i=6',long:1800});await p.ev(()=>window.go);let n=0;await p.ev(async()=>{window.CL=[];for(let i=0;i<8;i++){const m=new Image;m.src='_t/c'+i+'.png';await m.decode();CL.push(m)}});
for(const j of J){const r=await p.ev(async js=>{const b=document.getElementById('b');const S=window.S1=await eval('(async()=>{'+js+'})()');FILM.use(S);STAGE.size(b.clientWidth,b.clientHeight);const P=STAGE.cast[0];if(S.spot&&!S.nospot)P.root.position.set(...S.spot);STAGE.step(.05);S.all(STAGE.R);for(let i=0;i<14;i++)STAGE.step(.05,i<13);return S.parts&&Object.values(S.parts).map(q=>q&&q.n).join()},j).catch(e=>'ERR '+e.message.slice(0,900));console.log(r);await p.pic('v'+n++)}
await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${J.length};w=${w};s=Image.new('RGB',(n*(w+4),${h}),'white')
for i in range(n):s.paste(Image.open(f'/home/claude/work/v6/s/v{i}.png').convert('RGB'),(i*(w+4),0))
s.save('/home/claude/work/v6/s/${out}.png')
E`);
