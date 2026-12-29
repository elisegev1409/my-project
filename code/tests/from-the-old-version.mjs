// somebody who used version 5 opens version 6: is everything still there, and does nothing break?
import {open} from './open.mjs';import {execSync} from 'child_process';const a=await open(412,849,{dpr:1,url:'http://localhost:8124/index.html'});await a.w(3000);
await a.ev(async()=>{S.name='Elliot';S.seen.f=1;S.light='#19d3c5';S.pts=1180;S.coins=640;Object.assign(S,{place:'terrace',pose:'hip'});try{wearSet(mixes(1)[0])}catch(e){}show('you');save()});await a.w(1500);await a.ev(()=>{try{postLook()}catch(e){console.log('post',e.message)}});await a.w(3000);await a.ev(()=>{try{S.doing='soccer';save();saveNow()}catch(e){}});await a.w(500);
const st=await a.ev(()=>JSON.stringify(Object.fromEntries(Object.entries(localStorage))));console.log('version 5 saved',st.length,'letters',await a.ev(()=>JSON.stringify([S.closet.length,Object.keys(S.posts).length,S.place,S.pose])));await a.shut();
const b=await open(412,849,{dpr:1,init:`if(!sessionStorage.x){sessionStorage.x=1;const o=${st};for(const k in o)localStorage.setItem(k,o[k])}`});await b.w(4000);console.log('version 6 opens it',await b.ev(()=>JSON.stringify([S.name,S.light,S.pts,S.coins,S.closet.length,S.closet.slice(0,3).map(x=>x.n),Object.keys(S.posts).length,S.place,S.pose,S.doing])));let i=0;
for(const f of['show("you")','goMe("closet")','daysPage()','endSub(1);goMe("room")','goMe("pose")','openPage("me")','shutPage(1);show("battle")','show("friends")','S.doing="";goMe("home")']){await b.ev(f+';0').catch(e=>console.log('ERR',f,e.message.slice(0,200)));await b.w(4500);await b.ev(()=>{FILM.qual=2;STAGE.q=1;STAGE.thrift=0;const e=STAGE.el;if(e?.clientWidth&&STAGE.on){STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<8;i++)STAGE.step(.05,i<7)}}).catch(e=>console.log('step',e.message.slice(0,200)));await b.pic('o'+i++)}
console.log(b.errs.length,'errors');await b.shut();execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(9*290,600))
for i in range(9):s.paste(Image.open('pictures/o%d.png'%i).convert('RGB').resize((286,590)),(i*290,0))
s.save('pictures/w1.png')"`);
