// the showroom: opens it, looks at the first ones, puts one on, and back
import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:1,long:1500});await p.w(2500);await p.ev(()=>{S.seen.f=S.seen.f8=S.seen.fh=1;S.seen.of=iso(now);$('hint').hidden=true});
const HQ=async n=>{await p.ev(()=>{const r=STAGE.run;FILM.qual=2;STAGE.q=1;const e=STAGE.el;STAGE.size(e.clientWidth,e.clientHeight);FILM.set.all?.(STAGE.R);for(let i=0;i<10;i++)STAGE.step(.04,i<9)}).catch(e=>console.log('HQ',e.message.slice(0,200)));await p.pic(n)};
const f=process.argv[2]||'6';await p.ev(f=>{homeT=0;sort=+f;feed()},f);await p.w(6000);await HQ('sr0');await p.ev(()=>goTo(2));await p.w(6000);await HQ('sr1');if(f=='6'){await p.ev(()=>cards.get(2).querySelector('[data-a=puton]').click());await p.w(5000);await HQ('sr2')}else{await p.ev(()=>goTo(3));await p.w(6000);await HQ('sr2')}await p.ev(()=>goTo(4));await p.w(6000);await HQ('sr3');await p.ev(()=>goTo(5));await p.w(6000);await HQ('sr4');
console.log(await p.ev(()=>LIST.slice(0,8).map(x=>[x.id,x.name,x.it?.[0],x.cast,x.w].join(' ')).join(' | ')),p.errs.length,'errors');await p.shut();execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(5*412,849))
for i in range(5): s.paste(Image.open('pictures/sr%d.png'%i).convert('RGB'),(i*412,0))
s.save('pictures/${process.argv[3]||'sr'}.png')"`);
