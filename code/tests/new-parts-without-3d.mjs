// everything new in version 7 on a phone without 3D: nothing may break and there must always be something to see
import {open} from './open.mjs';import {execSync} from 'child_process';const p=await open(412,849,{dpr:1,init:"const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return/webgl/.test(t)?null:g.call(this,t,...a)}"});await p.w(1500);await p.ev(()=>{S.seen.f=S.seen.f8=1;S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);$('hint').hidden=true});console.log('3D',await p.ev(()=>OK3));
const st=[['sort=0;show("feed");feed()',1500],['sort=2;feed()',1500],['sort=4;feed()',1500],['algoPage()',1200],['endSub(1);outPage(outTrend()[0].id)',1500],['endSub(1);watchB(BT0()[0])',1800],['endSub(1);seasonPage()',1200],['endSub(1);show("friends")',3000],['friendPop(FR[0])',1200],['meet(FR[0],"hug")',2500],['unpop();FUN.go?.("moves")',1200],['unpop();sigNew()',1500],['unpop();sigIn(SIGF[0])',1800],['$("sigp")?.remove();wearPop(POSTS[1])',1500],['unpop();show("world");WGO={ci:XCITY[12],pan:"now"};show("world")',3500],['show("you")',2000],['goMe("moves")',1500]];let i=0;
for(const[f,w]of st){await p.ev(f+';0').catch(e=>console.log('ERR',f,e.message.slice(0,200)));await p.w(w);await p.pic('n'+i++)}
console.log(p.errs.length,'errors',p.errs.slice(0,4).join('\n').slice(0,900));await p.shut();execSync(`python3 - <<'E'
from PIL import Image
n=${st.length};c=9;s=Image.new('RGB',(c*290,-(-n//c)*600))
for i in range(n):s.paste(Image.open('pictures/n%d.png'%i).convert('RGB').resize((286,590)),(i%c*290,i//c*600))
s.save('pictures/n3b.png')
E`);
