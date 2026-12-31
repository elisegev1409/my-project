// many people at once, from the knees up: node ppl.mjs out "0,1,2" "none,open" zoom
import {chromium} from 'playwright';import {execSync} from 'child_process';
const [out,ids='0,1,2',poses='open',fr='.95,2.1']=process.argv.slice(2),[ay,dz]=fr.split(',').map(Number);const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});
const p=await b.newPage({viewport:{width:300,height:400},deviceScaleFactor:1});if(process.env.SUB){const[x,y]=process.env.SUB.split('=>');await p.route('**/garm.js*',async r=>{const q=await r.fetch();let t=await q.text();if(!t.includes(x))console.log('not found');r.fulfill({response:q,body:t.replace(x,y)})})}p.on('pageerror',e=>console.log('ERR',e.message.slice(0,300)));let n=0;const L=[];
for(const id of ids.split(',')){await p.goto(`http://localhost:8123/w.html?i=${id}&q=2`);await p.evaluate(()=>go).catch(e=>console.log(id,e.message.slice(0,200)));await p.waitForTimeout(150);await p.evaluate(()=>{window.P=STAGE.cast[0];FILM.qual=2;return P.sharp()}).catch(()=>0);
 for(const ps of poses.split(',')){await p.evaluate(([ps,ay,dz])=>{const o=POSES?.[ps]||{v:ps};P.pose(ps=='none'?null:{...o,v:ps},.05);adv(1.2);TU.shot=()=>({p:[0,ay+.12,dz],a:[0,ay,0],near:.05,far:30,f:34,fov:34});adv(.05)},[ps,ay,dz]).catch(e=>console.log(id,e.message.slice(0,300)));await p.screenshot({path:`pictures/pp_${n}.png`});L.push(id+' '+ps);n++}}
await b.close();execSync(`python3 -c "
from PIL import Image,ImageDraw
n=${n};c=min(n,8);r=(n+c-1)//c;s=Image.new('RGB',(c*304,r*404));L='${L.join('|')}'.split('|')
for i in range(n):
    im=Image.open('pictures/pp_%d.png'%i).convert('RGB');ImageDraw.Draw(im).text((6,6),L[i],fill='yellow');s.paste(im,((i%c)*304,(i//c)*404))
s.save('pictures/${out}.png')"`);
