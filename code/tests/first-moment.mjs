import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:1,long:1200});let n=0;for(let i=0;i<8;i++){await p.w(i?1400:300);await p.pic('_in'+n++);console.log(JSON.stringify(await p.ev(()=>[STROLL.P?STROLL.ph:'-',+(STAGE.cast[0]?.root.position.z||0).toFixed(2),STAGE.cast[0]?.now,cards.get(0)?.className]).catch(()=>0)))}
console.log(p.errs.length,'errors');await p.shut();execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(8*250,515))
for i in range(8): s.paste(Image.open('pictures/_in%d.png'%i).convert('RGB').resize((250,515)),(i*250,0))
s.save('pictures/in.png')"`);
