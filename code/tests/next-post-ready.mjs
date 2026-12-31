// is the next post ready before you swipe? the photo made ahead must look like the living card
import {open} from './open.mjs';const p=await open(412,849,{dpr:1,long:1500});await p.w(7000);await p.ev(()=>{S.seen.f=S.seen.f8=1;$('hint').hidden=true});await p.still();
const r=await p.ev(async()=>{FILM.qual=2;STAGE.q=1;const e=STAGE.el;STAGE.size(e.clientWidth,e.clientHeight);FILM.set.all(STAGE.R);const t0=performance.now(),log=[];for(let i=0;i<240;i++){const t=performance.now();STAGE.step(.033);log.push(Math.round(performance.now()-t));if(cards.get(1).classList.contains('shot')){log.push('ready after '+(i+1)+' pictures');break}if(i%10==9)await wait(30)}return{log:log.join(' '),cards:[...cards].map(([k,c])=>k+c.className).join(' | '),live:STAGE.el._i,set:[...RMS].find(x=>x[1]==FILM.set)?.[0]}});console.log(JSON.stringify(r));
await p.ev(()=>{for(let i=0;i<4;i++)STAGE.step(.033);const e=$('fs');e.style.scrollSnapType='none';e.scrollTop=FH*.45});await p.w(300);await p.pic('ah0');
await p.ev(()=>{$('fs').scrollTop=FH*.55;STAGE.step(.016)});await p.w(200);await p.pic('ah1');
await p.ev(()=>{const e=$('fs');e.scrollTop=FH;for(let i=0;i<3;i++)STAGE.step(.016)});await p.w(200);await p.pic('ah2');
await p.ev(()=>{const e=$('fs');e.scrollTop=FH*.7;for(let i=0;i<3;i++)STAGE.step(.016)});await p.w(200);await p.pic('ah3');console.log(p.errs.length,'errors');await p.shut();
