// still pictures of the places: the light tunnels, my room, my cars. node mkw.mjs
import {open} from '../../tests/open.mjs';import {execSync} from 'child_process';const p=await open(460,620,{dpr:1,long:900});await p.w(3000);await p.still();
await p.ev(()=>{S.seen.f=S.seen.f8=1;$('hint').hidden=true;hush();clearCards?.();const d=document.createElement('div');d.id='mkw';d.style.cssText='position:fixed;inset:0;z-index:99999;background:#000';document.body.append(d);window.SHOOT=async(n)=>{FILM.qual=2;STAGE.q=1;STAGE.thrift=0;STAGE.size(460,620);for(let i=0;i<n;i++)STAGE.step(.06,i<n-1)}});
const P='../app/pics/',keep=(n,box)=>execSync(`python3 -c "
from PIL import Image
i=Image.open('pictures/mk.png').convert('RGB').crop(${box||'(0,0,460,620)'});i.resize((300,int(300*i.height/i.width)),Image.LANCZOS).save('${P}w_${n}.webp',quality=80,method=6);print('${n}')"`,{stdio:'inherit'});
for(const k of await p.ev(()=>Object.keys(TUNNEL.LOOKS))){await p.ev(async k=>{const me=await wear();onStage($('mkw'),'garden',[.1,.8],[me],{tun:TUNNEL.LOOKS[k]});STAGE.run(false);TUN.theme(TUNNEL.LOOKS[k],1);me.root.visible=false;await SHOOT(26)},k);await p.pic('mk');keep(k)}
await p.ev(async()=>{const me=await wear();me.root.visible=true;const s=await roomSet('me');inSet($('mkw'),s,[me],{});STAGE.run(false);me.root.visible=false;await SHOOT(24)}).catch(e=>console.log('room',e.message));await p.pic('mk');keep('room');
await p.ev(async()=>{const me=await wear();S.cars=[{id:'a',n:'Mine',t:'suv',c:'#ff5a1f',c2:'#14121c',f:0,ok:1},{id:'b',n:'Two',t:'compact',c:'#2fd6d0',c2:'#14121c',f:1,ok:1}];const s=await garSet(S.cars);inSet($('mkw'),s,[me],{});STAGE.run(false);me.root.visible=false;await SHOOT(24)}).catch(e=>console.log('cars',e.message));await p.pic('mk');keep('cars');
console.log(p.errs.length,'errors');await p.shut();
