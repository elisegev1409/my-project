// the example photos for the scanner: one of our own people in our own clothes in front of a plain wall, front and back, like a photo from a phone
import {open} from '../../tests/open.mjs';import {execSync} from 'child_process';const p=await open(760,1240,{dpr:1,url:'http://localhost:8123/w.html?i=3&sc=studio&pal=d8d2c6,e6e0d4,ffffff&box=.115,.885',long:1500});await p.ev(()=>window.go);
await p.ev(async()=>{FILM.qual=2;const P=STAGE.cast[0];P.look({top:{pt:['nylon','#2f7d5b'],zc:'#e9ebef',sl:['nylon','#1f3f8f']},tc:'track',bot:{pt:['denim','#2f4a78','#6f8fc0']},bc:'jeans',sh:['low','#f4f2ec','#ece8de','#ff8a2a']});await P.ready;P.gaze=0;P.play('breathe',0,1);TU.look.dof=0;adv(.05);TU.all(STAGE.R);adv(1);await P.sharp()});
await p.w(600);for(const[n,y]of[['a',0],['b',Math.PI]]){await p.ev(y=>{const P=STAGE.cast[0];P.face0=y;P.yaw=0;adv(.6)},y);await p.pic('ex_'+n)}
console.log(p.errs.length);await p.shut();execSync(`python3 -c "
from PIL import Image,ImageFilter
for n in 'ab':
    im=Image.open('pictures/ex_%s.png'%n).convert('RGB');im.save('../app/pics/ex_%s.webp'%n,quality=82,method=6);print(im.size)
a=Image.open('pictures/ex_a.png').convert('RGB').resize((456,744));b=Image.open('pictures/ex_b.png').convert('RGB').resize((456,744));s=Image.new('RGB',(912,744));s.paste(a,(0,0));s.paste(b,(456,0));s.save('pictures/exs.png')"`,{stdio:'inherit'});
