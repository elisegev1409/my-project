// a pretend clock: first fast frames, then slow ones, then fast again
import {open} from './open.mjs';const p=await open(200,320,{dpr:2,init:"window.STEP=8;let T0=0;const o=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=c=>o(()=>c(T0+=window.STEP/ (window.NCB||1)));"});await p.w(2500);await p.ev(()=>{show('world')});await p.w(2500);
const see=async(t,n)=>{for(let i=0;i<n;i++){await p.w(5000);console.log(t,JSON.stringify(await p.ev(()=>[+STAGE.q.toFixed(2),STAGE.thrift])))}};
await see('fast',1);await p.ev(()=>{window.STEP=90});await see('slow',5);await p.ev(()=>{window.STEP=8});await see('fast again',14);console.log(p.errs.length);await p.shut();
