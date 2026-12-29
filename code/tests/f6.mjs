// the feed of version 6 at rest and between two cards
import {open} from './ap.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:1,long:900});await p.w(5000);await p.still();await p.ev(()=>{FILM.qual=2;STAGE.q=1});await p.step(1.5);await p.pic('v0');await p.ev(()=>{const f=$('fs');f.style.scrollSnapType='none';f.scrollTop=FH*.42});await p.w(300);await p.step(.3);await p.pic('v1');await p.ev(()=>{$('fs').scrollTop=FH;$('fs').style.scrollSnapType=''});await p.w(2500);await p.step(2);await p.pic('v2');await p.ev(()=>{$('fs').scrollTop=FH*3});await p.w(3000);await p.step(2);await p.pic('v3');console.log(await p.ev(()=>JSON.stringify([Object.keys(STAGE.people),PR.size,STAGE.cast.length,STAGE.R.info.memory])));console.log(p.errs.length,'errors');await p.shut();
execSync(`python3 - <<'E'
from PIL import Image
n=4;s=Image.new('RGB',(n*416,849),'white')
for i in range(n):s.paste(Image.open(f'/home/claude/work/v6/s/v{i}.png').convert('RGB'),(i*416,0))
s.save('/home/claude/work/v6/s/f6.png')
E`);
