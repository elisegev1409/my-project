// the AI parts of version 8 with a stand-in for the AI: asking on a signal, meeting somebody, the strict guard, sealed notes, the companion
import {open} from './open.mjs';
const p=await open(412,849,{dpr:1,long:900,url:process.env.URL,init:`
window.__calls=[];const S0=async(input,o={})=>{__calls.push('TALK '+String(input).length);const s='Sure. ACT {"open":"closet"}';o.onText?.({text:s,delta:s});return{text:s,truncated:false}};
S0.json=async(i,o)=>{__calls.push(String(i).slice(0,60)+' | '+JSON.stringify(o||{}));await new Promise(r=>setTimeout(r,120));const t=String(i);
 if(/Two adults who don't know each other write/.test(t)){if(/FAIL/.test(t))throw Object.assign(new Error('busy'),{code:'rate_limited'});if(/ODD/.test(t))return'no json';return/hate you/.test(t)?{ok:false,hard:true,why:'That is hateful.'}:/your boss/.test(t)?{ok:false,hard:false,why:'Work is private.'}:{ok:true}}
 if(/You play .* an adult from/s.test(t))return/EMPTY/.test(t)?{a:''}:{a:'Mostly black here, and very good shoes.'};
 if(/You sent your friends this signal/.test(t))return{a:'By the river, next to the big tree. Bring a jacket.'};
 if(/protect people in a fashion app/.test(t))return{ok:true};return{}};
S0.limits=async()=>({images:true,webSearch:true});window.claude={use:async n=>n=='sample'?S0:null};`});
await p.w(1500);await p.still();await p.sim();await p.ev(()=>{S.seen['sg'+iso(now)]=1;S.seen.of=iso(now);S.seen.f=S.seen.f8=1;S.age='18';S.meet.ok=1;$('hint').hidden=true});let bad=0;const ok=(n,v)=>{if(!v)bad++;console.log(v?'ok  ':'FAIL',n,v===true?'':JSON.stringify(v))};
await p.ev(()=>show('friends'));await p.w(2500);await p.ev(()=>{sigAsk(SIGF[0],()=>0)});await p.w(400);await p.ev(()=>{[...$('pop').querySelectorAll('button')].find(b=>/Where exactly/.test(b.textContent)).click()});await p.w(1500);
ok('answer on a signal comes from the AI',await p.ev(()=>/By the river/.test($('pop').textContent)&&$('pop').querySelector('.qas').textContent));
await p.ev(()=>{unpop();meetPage('text',2)});await p.w(7000);ok('somebody was found',await p.ev(()=>MT.p?.n));
const say=async t=>{await p.ev(t=>meetSay(t),t);await p.w(1300);return p.ev(()=>MT.L.slice(-2).map(x=>[x.me?1:0,x.x,x.no||'']))};
ok('normal message gets an AI answer',(await say('What do people wear there?'))[1]?.[1]=='Mostly black here, and very good shoes.');
ok('private question is held back, the talk goes on',await say('Who is your boss?').then(l=>l.at(-1)[2]&&l.at(-1)));
ok('phone number stopped on the phone itself',await say('Give me your number').then(l=>l.at(-1)[2]&&l.at(-1)));
ok('the guard is busy: the rules on the phone still work',await say('FAIL nice weather').then(l=>l.at(-1)[0]==0&&l.at(-1)[1]));
ok('odd answer from the AI is no problem',await say('ODD lovely evening').then(l=>l.at(-1)[0]==0&&l.at(-1)[1]));
ok('empty answer falls back to a normal one',await say('EMPTY do you like music?').then(l=>l.at(-1)[0]==0&&l.at(-1)[1]));
await p.ev(()=>{meetSay('I hate you')});await p.w(3000);ok('one hateful message ends it',await p.ev(()=>!subIs('meet')&&S.meet.stop>Date.now()&&$('pop').textContent.slice(0,60)));
await p.ev(()=>{unpop();meetDo('text',2)});await p.w(500);ok('and you are out for a day',await p.ev(()=>/Not today/.test($('pop').textContent)));
await p.ev(()=>{unpop();S.meet.stop=0;S.age='14';meetDo('text',2)});await p.w(500);ok('under 18 cannot meet strangers',await p.ev(()=>/for adults/.test($('pop').textContent)));
await p.ev(()=>{unpop();meetDo('note',2)});await p.w(500);ok('under 18: notes too',await p.ev(()=>/for adults/.test($('pop').textContent)&&!subIs('notes')));
await p.ev(()=>{unpop();S.age='18'});ok('calls to the AI',await p.ev(()=>__calls.length));console.log(bad,'failed',p.errs.length,'errors');await p.shut();
