# all real clothes into a few files: list.js (names), p*.js (small pictures), w*.js (what is needed to wear them)
import json,os,base64,glob,math
W='/home/claude/assets/wearout/';F='/home/claude/assets/flatout/';O='/home/claude/work/v6/app/wear/';os.makedirs(O,exist_ok=True)
for f in glob.glob(O+'*'):os.remove(f)
# id|name|sort|shops|price
S='''mh01-gray|Button hoodie|Hoodie|Casual,Street|59
mh02-black|Black hoodie|Hoodie|Street,Minimal|62
mh04-green|Mint crew|Sweater|Soft color,Sport|48
mh05-white|Two-tone crew|Sweater|Casual,Stripes|52
mh06-blue|Cobalt zip hoodie|Hoodie|Bold color,Sport|64
mh10-blue|Deep blue crew|Sweater|Denim,Minimal|49
mh11-white|Cloud crew|Sweater|Minimal,Knit|55
mh13-blue|Teal zip hoodie|Hoodie|Street,Casual|66
mj01-yellow|Lime rain jacket|Jacket|Bold color,Sport|89
mj02-green|Neon half zip|Jacket|Sport,Bold color|74
mj04-black|Night half zip|Jacket|Minimal,Smart|78
mj06-blue|Track jacket|Jacket|Sport,Vintage|72
mj07-red|Red fleece|Jacket|Bold color,Vintage|68
mj08-gray|Charcoal fleece|Jacket|Casual,Smart|69
mj12-orange|Amber half zip|Jacket|Vintage,Print|71
ms01-blue|Navy tee|Tee|Smart,Minimal|24
ms02-gray|White tee|Tee|Minimal,Casual|22
ms04-orange|Orange tee|Tee|Bold color,Print|24
ms05-blue|Sea green tee|Tee|Sport,Casual|24
ms06-blue|Sky tee|Tee|Soft color,Denim|24
ms07-green|Stone tee|Tee|Street,Casual|24
ms09-blue|Royal tee|Tee|Bold color,Sport|26
ms11-green|Mint tee|Tee|Soft color,Print|24
ms12-red|Red tee|Tee|Stripes,Bold color|24
mt01-red|Red tank|Tank|Sport,Street|19
mt05-blue|Ice tank|Tank|Soft color,Sport|19
mt08-green|Green tank|Tank|Sport,Print|19
mt10-yellow|Lemon tank|Tank|Bold color,Soft color|19
wh01-green|Emerald drape top|Sweater|Smart,Vintage|54
wh07-gray|Fog zip hoodie|Hoodie|Casual,Knit|67
wh08-white|White sport hoodie|Hoodie|Sport,Minimal|69
wh09-purple|Violet two-tone hoodie|Hoodie|Bold color,Street|64
wh11-blue|Ocean hoodie|Hoodie|Denim,Casual|61
wj01-red|Coral gathered jacket|Jacket|Bold color,Print|79
wj02-gray|Navy cowl top|Sweater|Smart,Knit|58
wj04-white|White jacket|Jacket|Minimal,Smart|92
wj05-brown|Cocoa jacket|Jacket|Vintage,Knit|84
wj06-purple|Purple puffer|Jacket|Street,Bold color|119
wj07-purple|Plum jacket|Jacket|Vintage,Sport|82
wj09-green|Mint half zip|Jacket|Soft color,Sport|74
wj10-yellow|Lime half zip|Jacket|Sport,Bold color|74
wj11-blue|Ocean half zip|Jacket|Denim,Sport|76
ws02-green|Green V tee|Tee|Casual,Print|24
ws03-red|Gathered red tee|Tee|Smart,Vintage|29
ws04-green|Emerald tee|Tee|Print,Vintage|26
ws09-blue|Sky scoop tee|Tee|Soft color,Denim|24
ws10-red|Pink V tee|Tee|Soft color,Casual|24
ws12-orange|Peach tee|Tee|Soft color,Print|24
wt01-blue|Cobalt tank|Tank|Bold color,Denim|19
wt02-orange|Mango tank|Tank|Print,Bold color|19
wt04-blue|Striped tank|Tank|Stripes,Casual|21
wt05-purple|Violet tank|Tank|Street,Sport|21
wt06-blue|Sky tank|Tank|Denim,Sport|19
wt07-green|Mint tank|Tank|Soft color,Knit|19
mp01-gray|Gray joggers|Joggers|Casual,Street|46
mp03-black|Black track pants|Pants|Minimal,Sport|49
mp05-blue|Cobalt track pants|Pants|Bold color,Sport|49
mp06-gray|Slate pants|Pants|Smart,Minimal|58
mp07-blue|Sky track pants|Pants|Soft color,Bold color|49
mp08-green|Forest cargo|Pants|Vintage,Street|64
mp11-brown|Khaki cargo|Pants|Casual,Print|64
mp12-black|Night pants|Pants|Street,Smart|55
wp01-gray|Charcoal leggings|Leggings|Sport,Minimal|42
wp02-blue|Lilac leggings|Leggings|Soft color,Sport|42
wp03-blue|Cobalt cargo|Pants|Street,Bold color|66
wp04-blue|Silver pants|Pants|Minimal,Smart|59
wp05-gray|Fog leggings|Leggings|Knit,Casual|42
wp06-black|Black leggings|Leggings|Minimal,Sport|42
wp12-gray|Aqua band capri|Capri|Sport,Print|39
wp13-orange|Peach joggers|Joggers|Soft color,Casual|46
msh01-blue|Cobalt shorts|Shorts|Bold color,Sport|34
msh02-black|Black shorts|Shorts|Street,Minimal|34
msh04-gray|Stone shorts|Shorts|Casual,Vintage|34
msh09-blue|Shiny sky shorts|Shorts|Sport,Soft color|36
msh12-red|Red shorts|Shorts|Stripes,Sport|34
wsh02-gray|Cloud shorts|Shorts|Soft color,Casual|29
wsh07-black|Night shorts|Shorts|Sport,Street|29
wsh08-purple|Violet shorts|Shorts|Bold color,Street|29
wsh11-blue|Teal shorts|Shorts|Print,Sport|29'''.split('\n')
KS={'dress':'Dress','hat':'Hat','longsleeve':'Knit','outwear':'Coat','pants':'Pants','shirt':'Shirt','shoes':'Shoes','shorts':'Shorts','skirt':'Skirt','t-shirt':'Tee'}
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
L=[];P=[];WW=[]
LEN={'Hoodie':1,'Sweater':1,'Jacket':1,'Tee':.40,'Tank':.13,'Pants':1,'Joggers':1,'Leggings':1,'Capri':.72,'Shorts':.46}
for l in S:
    i,n,k,sh,pr=l.split('|');j=json.load(open(W+i+'.json'));x={'id':i,'n':n,'k':k,'part':j['part'],'c':j['c'],'g':i[0],'s':sh.split(','),'pr':int(pr),'len':LEN[k],'st':1};P.append((i,b(W+i+'_p.webp')));WW.append((i,{'f':b(W+i+'_f.webp'),'b':b(W+i+'_b.webp'),'rf':j['rf'],'rb':j['rb']}));x['w']=1;L.append(x)
PR={'dress':69,'hat':25,'longsleeve':49,'outwear':129,'pants':59,'shirt':45,'shoes':79,'shorts':35,'skirt':45,'t-shirt':22}
for e in json.load(open(F+'flat.json')):
    i=e['id'];x={'id':i,'n':e['n'],'k':KS[e['k']],'part':e['part'],'c':e['c'],'pr':PR[e['k']]}
    if e['k']=='t-shirt' and False:pass
    if 'len' in e:x['len']=round(e['len'],2)
    P.append((i,b(F+i+'_p.webp')));d={'s':b(F+i+'_s.webp')}
    if 'rf' in e:d.update({'f':b(F+i+'_f.webp'),'rf':e['rf']});x['w']=1
    WW.append((i,d));L.append(x)
by={x['id']:x for x in L};n=48
for q in range(math.ceil(len(P)/n)):
    c=P[q*n:q*n+n]
    for i,_ in c:by[i]['pp']='p%d'%q
    open(O+'p%d.js'%q,'w').write('WEARP('+json.dumps('p%d'%q)+','+json.dumps(dict(c),separators=(',',':'))+')')
n=14
for q in range(math.ceil(len(WW)/n)):
    c=WW[q*n:q*n+n]
    for i,_ in c:by[i]['pk']='w%d'%q
    open(O+'w%d.js'%q,'w').write('WEARP('+json.dumps('w%d'%q)+','+json.dumps(dict(c),separators=(',',':'))+')')
open(O+'list.js','w').write('// every real piece in the app: name, sort, colour, which shops have it, price\nconst WEARL=[\n'+',\n'.join(json.dumps(x,separators=(',',':')) for x in L)+'];\n')
print(len(L),os.popen('ls -la '+O+" | awk '{print $5,$9}'").read())
