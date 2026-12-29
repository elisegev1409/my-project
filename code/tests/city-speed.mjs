import {open} from './open.mjs';const p=await open(420,866,{dpr:1.25});await p.w(400);await p.still();
await p.ev(()=>{show('world')});await p.w(2500);await p.step(.2);await p.pic('n0');let n=1;
const city=async(c,hr)=>{await p.ev(([i,hr])=>{WO.hour=hr;window._ok=0;goCity(i).then?.(()=>window._ok=1)},[c,hr]);for(let k=0;k<40;k++){await p.step(.25,.125);await p.w(200);if(await p.ev(()=>window._ok))break}await p.w(400)};
await city(6,null);await p.ev(()=>{setUp(0);const q=W3.data.q;Object.assign(q,{x:0,z:0,d:560,td:560,p:.4,tp:.4,yaw:.6,tyaw:.6})});await p.step(1,.2);await p.pic('n1');
for(const[car,st]of[[false,6],[true,5]]){await p.ev(c=>{const s=SHOPS.find(s=>s.city==6);goThere({x:s.x,y:s.y,name:s.name,s},c)},car);await p.w(car?600:5000);for(let i=0;i<st*4;i++)await p.step(.25,.05);await p.pic('n'+(++n));}
await city(5,12);for(const[car,st]of[[false,5],[true,6]]){await p.ev(c=>{const s=SHOPS.find(s=>s.city==5);goThere({x:s.x,y:s.y,name:s.name,s},c)},car);await p.w(car?600:4000);for(let i=0;i<st*4;i++)await p.step(.25,.05);await p.pic('n'+(++n));}
console.log(p.errs.length,'errors',n);await p.shut();
