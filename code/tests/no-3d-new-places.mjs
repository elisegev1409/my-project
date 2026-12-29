// the new places: without 3D, and when the phone takes the 3D away in the middle
import {open} from './open.mjs';import {execSync} from 'child_process';const CAR="S.cars=[{id:'x',n:'My car',t:'suv',c:'#ff3a1f',c2:'#111418',f:'metal',ok:1}];S.car='x';S.drv={see:1,voice:0,view:'behind'};";
if(process.argv[2]!='lost'){const p=await open(412,849,{dpr:1,init:"const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return/webgl/.test(t)?null:g.call(this,t,...a)}"});await p.w(1500);let i=0;
for(const[n,f]of[['store','show("world");storePage(SHOPS[0])'],['room','unpop();endSub(1);goMe("room")'],['cars',CAR+'goMe("cars")'],['drive','driveAsk()'],['map','unpop();WGO={ci:0,pan:"now"};show("world")'],['go','goPop({x:1130,y:60,name:"Azrieli"})'],['lib','unpop();libPage()'],['friends','endSub(1);show("friends")'],['share','show("you");shareOut()'],['orders','unpop();ordersPage()']]){await p.ev(f).catch(e=>console.log('ERR',n,e.message.slice(0,300)));await p.w(2200);await p.pic('x'+i++)}console.log('no 3D',p.errs.length,'errors');await p.shut();
execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(10*260,536))
for i in range(10):s.paste(Image.open('pictures/x%d.png'%i).convert('RGB').resize((256,528)),(i*260,0))
s.save('pictures/w1.png')"`)}
{const p=await open(412,849,{dpr:1,long:700});await p.w(2500);let i=0;const T=[['store','show("world");storePage(SHOPS[0])',9000],['room','endSub(1);goMe("room")',7000],['cars',CAR+'goMe("cars")',7000],['friends','show("friends")',12000],['drive','WGO={ci:0,pan:"now"};show("world");(async()=>{for(let i=0;i<100&&(W3.ci!=0||$("v-world").querySelector(".mist"));i++)await wait(150);const r=W3.route(-520,520,1130,60,true);await goThere({x:1130,y:60,name:"Azrieli"},true,r);W3.jump(300)})();0',16000]];
for(const[n,f,w]of T.filter(t=>process.argv[3]?process.argv[3].includes(t[0]):1)){await p.ev(f).catch(e=>console.log('ERR',n,e.message.slice(0,300)));await p.w(w);console.log(n,await p.ev(()=>{const e=STAGE.R?.getContext().getExtension('WEBGL_lose_context');e?.loseContext();return[!!e,STAGE.cast.length,STAGE.R?.info.memory.textures]}));await p.w(w);console.log('  after',await p.ev(()=>[OK3,!!STAGE.R,STAGE.cast.length,tab,STAGE.R?.info.memory.textures,STAGE.R?.info.render.frame]));await p.ev(()=>{FILM.qual=2;STAGE.q=1;STAGE.thrift=0;const e=STAGE.el;if(!e?.clientWidth)return;STAGE.size(e.clientWidth,e.clientHeight);for(let i=0;i<8;i++)STAGE.step(.05,i<7)}).catch(e=>console.log('step',e.message.slice(0,300)));await p.pic('y'+i++)}console.log(p.errs.length,'errors, gl warnings',p.gl||0);await p.shut();
execSync(`python3 -c "
from PIL import Image
s=Image.new('RGB',(${process.argv[3]?2:5}*416,849))
for i in range(${process.argv[3]?2:5}):s.paste(Image.open('pictures/y%d.png'%i).convert('RGB'),(i*416,0))
s.save('pictures/w2.png')"`)}
