// the catalog: every piece is cut, sewn and hung like a real one (see garm.js), and its picture is a photo of exactly that piece.
// the pictures lie in a few packed files, and a file is only read when somebody looks at something in it
const WEARS={};window.WEARP=(k,o)=>{WEARS[k]=o};
const REAL=(()=>{const by=Object.fromEntries(WEARL.map(x=>[x.id,x])),job={},PX='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7',lru=(m,k,v,n)=>{m.delete(k);m.set(k,v);if(m.size>n)m.delete(m.keys().next().value);return v},U=s=>'data:image/webp;base64,'+s;
const pack=k=>job[k]??=new Promise((ok,no)=>{const e=document.createElement('script');e.src='wear/'+k+'.js';e.onload=()=>{e.remove();if(!WEARS[k]){delete job[k];return no(Error('clothes '+k))}for(const i of document.querySelectorAll('img[src*="#r="]')){const d=i.src.split('#r=')[1];if(WEARS[k][d])i.src=U(WEARS[k][d])}ok(WEARS[k])};e.onerror=()=>{delete job[k];e.remove();no(Error('clothes '+k))};document.head.append(e)});
// the picture of a piece. not there yet: an empty one, that fills itself in as soon as the file has come
const src=id=>{const x=by[id];if(!x)return PX;const p=WEARS[x.pp];if(p)return U(p[id]);pack(x.pp).catch(()=>0);return PX+'#r='+id};
const pic=async u=>{const i=new Image;i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;c.getContext('2d',{willReadFrequently:true}).drawImage(i,0,0);return c};
const imgs=new Map,img=async id=>{const h=imgs.get(id);if(h)return h;const x=by[id];if(!x)return null;await pack(x.pp);return lru(imgs,id,await pic(U(WEARS[x.pp][id])),70)},now=id=>imgs.get(id);
const D=(a,b)=>{const v=h=>[1,3,5].map(i=>parseInt(String(h||'#888888').slice(i,i+2),16)||0),p=v(a),q=v(b);return Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2])};
return{PX,src,img,now,pack,by,list:WEARL,dist:D,
 // what a piece is made of: how it is cut, the cloth, the little things
 cut(id){const w=by[id]?.w3;return w?{cut:w[0],pt:w[1],...(w[2]||{})}:null},
 // shoes from their color and what is worn with them. same words give the same shoes
 shoeFor(c,cut,seed=0){const K={blazer:['loaf','chel','heel'],coat:['chel','boot','loaf'],kurta:['loaf','sand'],leather:['boot','high','chel'],track:['run','high'],wind:['run','high'],bshorts:['run','high','slid'],hoodie:['high','low','run'],ziphood:['high','low'],bomber:['high','boot'],trucker:['high','boot','low'],puffer:['boot','high'],adress:['heel','flat','low'],kdress:['boot','heel'],maxi:['flat','sand'],blouse:['heel','flat','loaf'],mini:['boot','low','high'],midi:['flat','heel','sand']}[cut]||['low','high','run'],l=WEARL.filter(x=>x.part=='shoe'&&x.w3&&K.includes(x.w3[0]));return l.map(x=>[D(x.c,c)+K.indexOf(x.w3[0])*26+((seed*7+x.id.charCodeAt(2)*5)%23),x.id]).sort((a,b)=>a[0]-b[0])[0]?.[1]},
 of:(kind,part)=>WEARL.filter(x=>x.s?.includes(kind)&&(!part||x.part==part)),sort:k=>WEARL.filter(x=>x.k==k)}})();
