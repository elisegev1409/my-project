// close pictures of hands: node hand.mjs out "ids" "pose,pose" side
import {chromium} from 'playwright';import {execSync} from 'child_process';
const [out,ids='14,3',poses='hip,shift,open',sides='L,R',dist='.32']=process.argv.slice(2);const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});
const p=await b.newPage({viewport:{width:360,height:360},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message.slice(0,300)));const L=[];let n=0;
for(const id of ids.split(',')){await p.goto(`http://localhost:8123/w.html?i=${id}&q=2`);await p.evaluate(()=>go);await p.waitForTimeout(300);await p.evaluate(()=>{window.P=STAGE.cast[0];FILM.qual=2;return P.sharp()});
 for(const ps of poses.split(','))for(const s of sides.split(',')){await p.evaluate(async([ps,s,d])=>{const o=POSES?.[ps]||{v:ps};P.pose(ps=='none'?null:{...o,v:ps},.05);adv(1.2);const h=P.at(s+' Hand'),f=P.at(s+' Finger2'),e=P.at(s+' Forearm'),c=h.clone().lerp(e,.12);const V=STAGE.V;TU.shot=()=>({p:[c.x+(s=='L'?.14:-.14),c.y+.05,c.z+ +d],a:[c.x,c.y-.01,c.z],near:.02,far:30,f:34,fov:34});adv(.1)},[ps,s,dist]).catch(e=>console.log(e.message.slice(0,300)));await p.screenshot({path:`pictures/h_${n}.png`});L.push([id,ps,s]);n++}}
await b.close();execSync(`python3 -c "
from PIL import Image,ImageDraw
n=${n};c=min(n,7);r=(n+c-1)//c;s=Image.new('RGB',(c*364,r*364))
L=${JSON.stringify(L).replaceAll('"',"'")}
for i in range(n):
    im=Image.open('pictures/h_%d.png'%i).convert('RGB');ImageDraw.Draw(im).text((6,6),' '.join(L[i]),fill='yellow');s.paste(im,((i%c)*364,(i//c)*364))
s.save('pictures/${out}.png')"`);
