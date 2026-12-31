# the catalog and its photos into a few files: list.js (names, cuts, colors), p*.js (pictures)
import json,os,glob,base64,io,re,sys
from PIL import Image
O='/home/claude/work/v9/app/wear/';L=json.load(open('/home/claude/work/v9/tools/list9.json'));P='/tmp/photo/'
old={}
for f in glob.glob('/home/claude/work/v8/app/wear/p*.js'):
    t=open(f).read();m=re.search(r"WEARP\('?\"?(p\d)'?\"?,(\{.*\})\)",t,re.S);old.update(json.loads(m.group(2)))
b={};miss=[]
for x in L:
    p=P+x['id']+'.png'
    if x['k']=='Hat':b[x['id']]=old[x['id']];continue
    if not os.path.exists(p):miss.append(x['id']);continue
    im=Image.open(p).convert('RGBA');bb=im.getbbox();im=im.crop(bb) if bb else im;pad=6;q=Image.new('RGBA',(im.width+2*pad,im.height+2*pad));q.paste(im,(pad,pad));k=min(1,(380 if x['part']!='shoe' else 330)/max(q.size));q=q.resize((max(1,round(q.width*k)),max(1,round(q.height*k))),Image.LANCZOS);o=io.BytesIO();q.save(o,'WEBP',quality=80,alpha_quality=88,method=6);b[x['id']]=base64.b64encode(o.getvalue()).decode()
for f in glob.glob(O+'*.js'):os.remove(f)
# pieces that are looked at together lie together
ks=[('p0',lambda x:x['part']=='shoe' or x['k']=='Hat'),('p1',lambda x:x['part']=='bot'),('p2',lambda x:x['k'] in('Tee','Tank','Shirt','Blouse','Dress')),('p3',lambda x:x['k'] in('Hoodie','Sweater','Knit')),('p4',lambda x:True)];pk={k:{} for k,_ in ks}
for x in L:
    k=next(k for k,f in ks if f(x));x['pp']=k
    if x['id'] in b:pk[k][x['id']]=b[x['id']]
for k,v in pk.items():open(O+k+'.js','w').write(f"WEARP('{k}',{json.dumps(v,separators=(',',':'))})");print(k,len(v),os.path.getsize(O+k+'.js')//1024,'KB')
open(O+'list.js','w').write('// every piece in the app: name, kind, color, shops, price, and w3: how it is cut, its cloth and its colors (see garm.js)\nconst WEARL=[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in L)+'\n];\n')
print(len(L),'pieces, without a picture:',miss)
