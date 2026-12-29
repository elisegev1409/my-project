// real clothes: photos of real pieces that go onto the body and into closets, shops and rooms. they lie in a few packed files,
// and a file is only read when somebody wears something from it or looks at it
const WEARS={};window.WEARP=(k,o)=>{WEARS[k]=o};
const REAL=(()=>{const by=Object.fromEntries(WEARL.map(x=>[x.id,x])),job={},worn=new Map,PX='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7',lru=(m,k,v,n)=>{m.delete(k);m.set(k,v);if(m.size>n)m.delete(m.keys().next().value);return v},U=s=>'data:image/webp;base64,'+s;
const pack=k=>job[k]??=new Promise((ok,no)=>{const e=document.createElement('script');e.src='wear/'+k+'.js';e.onload=()=>{e.remove();if(!WEARS[k]){delete job[k];return no(Error('clothes '+k))}if(k[0]=='p')for(const i of document.querySelectorAll('img[src*="#r="]')){const d=i.src.split('#r=')[1];if(WEARS[k][d])i.src=U(WEARS[k][d])}ok(WEARS[k])};e.onerror=()=>{delete job[k];e.remove();no(Error('clothes '+k))};document.head.append(e)});
// the picture of a piece. not there yet: an empty one, that fills itself in as soon as the file has come
const src=id=>{const x=by[id];if(!x)return PX;const p=WEARS[x.pp];if(p)return U(p[id]);pack(x.pp).catch(()=>0);return PX+'#r='+id};
const pic=async u=>{const i=new Image;i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;c.getContext('2d',{willReadFrequently:true}).drawImage(i,0,0);return c};
const imgs=new Map,img=async id=>{const h=imgs.get(id);if(h)return h;const x=by[id];if(!x)return null;await pack(x.pp);return lru(imgs,id,await pic(U(WEARS[x.pp][id])),70)},now=id=>imgs.get(id);
const rig=s=>{const b=Uint8Array.from(atob(s),c=>c.charCodeAt(0)),v=new Int16Array(b.buffer),K=24,o=[];for(let r=0;r<5;r++){const a=new Float32Array(256);for(let i=0;i<64;i++){const f=i/63*(K-1),j=Math.min(K-2,Math.floor(f)),t=f-j;for(let q=0;q<4;q++)a[i*4+q]=(v[(r*K+j)*4+q]*(1-t)+v[(r*K+j+1)*4+q]*t)/8000}o.push(a)}return o};
// gets a piece ready to be worn: front, back, and where the body goes in it. pieces without that give their fabric
const get=async id=>{const h=worn.get(id);if(h)return lru(worn,id,h,12);const x=by[id];if(!x)return null;const d=(await pack(x.pk))[id],o={x};if(d.f){o.F={part:x.part,f:await pic(U(d.f)),rig:rig(d.rf)};o.F.c=o.F.f;if(d.b){o.K={part:x.part,f:await pic(U(d.b)),rig:rig(d.rb)};o.K.c=o.K.f}}else o.s=await pic(U(d.s));return lru(worn,id,o,12)};
const put=(P,part,id)=>{const o=worn.get(id);if(!o?.F)return;const k=part=='top'?'sid':'sid2';if(P[k]=='r'+id)return;SCAN.wear(P,o.F,o.K,o.K?2:1);P[k]='r'+id};
// a look with real pieces in it: loads them, and gives back what the body needs to know
const spec=async L=>{const o={...L};for(const k of['top','bot'])if(o[k]?.[0]=='real')o[k]={real:o[k][1]};L={...o};const len=[...(L.len||[])];for(const[k,j]of[['top',0],['bot',1]]){const id=L[k]?.real;if(!id)continue;const g=await get(id);if(!g){o[k]=null;continue}if(g.F){o[k]={real:id};if(g.x.len!=null)len[j]=g.x.len>=1?(j?1.02:1.0):g.x.len}else o[k]={img:g.s,s:3.4}}if(len.length)o.len=[len[0]??null,len[1]??null];return o};
return{PX,src,img,now,get,put,spec,pack,by,list:WEARL,of:(kind,part)=>WEARL.filter(x=>x.s?.includes(kind)&&(!part||x.part==part)),sort:k=>WEARL.filter(x=>x.k==k)}})();
STAGE.real=(P,part,id)=>REAL.put(P,part,id);
