// opens every page of version 8 once and looks for errors and for things that stick out on the side.
// node all8.mjs name    env: NO3D=1  W=360 H=640  URL=...  RM=1 (less movement)  PIC=1  FROM=0 TO=99
import {open} from './open.mjs';const out=process.argv[2]||'all',W=+(process.env.W||412),H=+(process.env.H||849);
const p=await open(W,H,{dpr:1,url:process.env.URL,long:700,ctx:process.env.RM?{reducedMotion:'reduce'}:{},init:process.env.NO3D?"const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return/webgl/.test(t)?null:g.call(this,t,...a)}":undefined});
await p.w(1500);await p.ev(()=>{S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);S.seen.f=S.seen.f8=1;S.age='18';S.meet.ok=1;$('hint').hidden=true});if(!process.env.NO3D){await p.still();await p.sim()}
const J=[
['home','goHome()'],['following','sort=1;show("feed");feed()'],['foryou','sort=0;show("feed");feed()'],['list2','sort=2;feed()'],['list3','sort=3;feed()'],['trending','sort=4;feed()'],['theme list','sort=5;feed()'],
['feed 2','sort=0;feed();goTo(2)'],
['buy','const s=shopById("s4");buyIt(["Wax print jacket","top",["wax","#f3a61c","#16306e"]],shipsTo(s)?s:shopById("s1"),{pr:59,img:POST(1).img})'],
['buy demo','document.querySelector("[data-by=buy]")?.click();document.querySelector("[data-by=demo]")?.click()'],
['packages','unpop();endSub(1);typeof pkgPage!="undefined"?pkgPage():show("you")'],
['storm','endSub(1);stormPage()'],['wear too','endSub(1);const q=POST(9);wearToo(q,STORM.of(q)||STORM.list?.()[0])'],
['tour','unpop();endSub(1);for(const c of[3,7,12,5])S.tour[c]={n:1+c%3,at:Date.now()-c*4e7};tourPage()'],['stamp','endSub(1);stampAsk({won:1,o:{city:9}})'],
['battle','document.getElementById("stp")?.remove();S.bt=null;show("battle")'],['battle go','$("b-start")?.click()'],['battle end','if(B){B.t=D;tick()}'],
['season','show("you");seasonPage()'],['story','seasonPage("story")'],
['recap','endSub(1);S.won=9;S.lost=4;recap()'],['recap 2','const e=$("show");for(let i=0;i<3;i++)e.dispatchEvent(new MouseEvent("click",{bubbles:true,clientX:innerWidth*.7,clientY:400}))'],['recap 3','const e=$("show");for(let i=0;i<4;i++)e.dispatchEvent(new MouseEvent("click",{bubbles:true,clientX:innerWidth*.7,clientY:400}))'],
['theme 0','$("show").querySelector("[data-rc=x]")?.click();themeGame()'],['theme 1','themeGame(1)'],['theme 2','themeGame(2)'],['theme 3','themeGame(3)'],
['friends','endSub(1);if(!$("show").hidden){$("show").hidden=true;$("show").innerHTML=""}FV="here";show("friends")'],['place','S.pot.me=900;FV="place";panF()'],['building','S.bdemo=Date.now()+9e6;panF()'],['music','FV="mus";panF()'],['signals','FV="sig";panF()'],['plans','FV="plans";panF()'],['talk','FV="talk";panF()'],
['dress code','codePop()'],['ask','unpop();sigAsk(SIGF[0],()=>0);SONG.stop()'],['say','unpop();dockDo("say")'],['fireworks','sayOff();fireAsk()'],['bubble','$("pzf")?.remove();typeof bubPop!="undefined"&&bubPop(8)'],
['rooms','unpop();roomsPage()'],['make a room','mrMake()'],['inside a room','unpop();mrEnter("afro")'],['say there','typeof mrSay!="undefined"&&mrSay()'],
['my house','typeof sayOff!="undefined"&&sayOff();unpop();endSub(1);S.hp=520;homePage()'],['kind','HX.tab="kind";hsPanel()'],['colors','HX.tab="color";hsPanel()'],['garden','HX.tab="garden";hsPanel()'],['who','HX.tab="who";hsPanel()'],['inside','HX.tab="in";hsPanel()'],['neighbor','hsGo(1)'],['friend house','endSub(1);homePage2(7)'],
['meet text','endSub(1);meetPage("text",2)'],['meet call','endSub(1);meetPage("call",2)'],['notes','endSub(1);notesPage(2)'],['note open','$("subc").querySelector("[data-n=\\"1\\"]")?.click()'],
['promote','endSub(1);show("you");adsPage()'],['promote store','endSub(1);adsPage({what:"store",kind:"Street",n:"Haifa Threads",url:"https://example.com/hoodie",from:"sup",land:"Portugal",days:9,mod:8})'],['models','endSub(1);modelPage()'],
['days','endSub(1);daysPage()'],['one day','$("subc").querySelectorAll("[data-day]:not([disabled])")[3]?.click()'],
['me','endSub(1);goMe("look")'],['closet','goMe("closet")'],['pose','goMe("pose")'],['room','goMe("room")'],['theme','goMe("theme")'],['cars','S.cars.length||carNew({ok:1});goMe("cars")'],['body','goMe("body")'],['light','goMe("light")'],
['places','homeDo("place")'],['settings','unpop();typeof setPage!="undefined"?setPage():typeof settings!="undefined"&&settings()'],
['world','unpop();endSub(1);show("world")'],['city now','WGO={ci:2,pan:"now"};show("feed");show("world")'],['city wall','WM.pan="wall";panW()'],['city top','WM.pan="top";panW()'],
['store','storePage(SHOPS[0])'],['page','endSub(1);openPage(3)'],['page 7','shutPage(1);openPage(7)'],['dress','shutPage(1);dressPage(9)'],['live','endSub(1);goLive()'],['share','endSub(1);unpop();show("you");shareOut()'],
['lib','unpop();endSub(1);libPage()'],['lib one','endSub(1);libPage("sari")'],['pal','endSub(1);callPal()'],['end','unpop();endSub(1);goHome()']];
const F=+(process.env.FROM||0),T=+(process.env.TO||J.length);let bad=0;
for(let i=F;i<Math.min(T,J.length);i++){const[n,j]=J[i],e0=p.errs.length;const r=await p.ev(`(async()=>{${j}\n})()`).catch(e=>'ERR '+e.message.slice(0,260));if(typeof r=='string'&&r.startsWith('ERR'))console.log(n,r);await p.w(process.env.PIC?1700:1100);
 // what sticks out to the right or left of the screen, although nothing around it can be scrolled sideways
 const o=await p.ev(()=>{const w=innerWidth,L=[];for(const e of document.querySelectorAll('body *')){if(L.length>5)break;const b=e.getBoundingClientRect();if(b.width<8||b.height<8||b.right<=w+2&&b.left>=-2)continue;const c=getComputedStyle(e);if(c.visibility=='hidden'||c.display=='none'||+c.opacity<.05)continue;let q=e.parentElement,ok=0;while(q&&q!=document.body){const s=getComputedStyle(q);if(/auto|scroll|hidden|clip/.test(s.overflowX)){ok=1;break}if(q.hidden||s.display=='none'){ok=1;break}q=q.parentElement}if(ok)continue;if(e.closest('svg,canvas,#pzl,#w-l,.fst,.hintx'))continue;L.push((e.id?'#'+e.id:'')+'.'+String(e.className?.baseVal??e.className).slice(0,30)+' '+Math.round(b.left)+'..'+Math.round(b.right)+' '+(e.textContent||'').trim().slice(0,24))}
  // words that are cut off inside a button
  for(const e of document.querySelectorAll('button')){if(L.length>9)break;const b=e.getBoundingClientRect();if(b.width<8||b.bottom<0||b.top>innerHeight||b.right<0||b.left>w)continue;if(e.scrollWidth>e.clientWidth+3&&getComputedStyle(e).textOverflow!='ellipsis'&&(e.textContent||'').trim()&&!e.querySelector('i,img,svg.big,canvas'))L.push('CUT '+(e.textContent||'').trim().slice(0,30)+' '+e.clientWidth+'<'+e.scrollWidth)}return L});
 if(o.length){bad++;console.log(`[${n}]`,o.join(' | '))}if(process.env.PIC)await p.pic(`${out}_${String(i).padStart(2,'0')}`);if(p.errs.length>e0)console.log('  ^ error at',n)}
console.log(J.length,'pages',p.errs.length,'errors',bad,'with something sticking out');await p.shut();
