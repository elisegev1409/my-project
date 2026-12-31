# every piece of the catalog as something that can really be worn: cut, cloth, colors. writes app/wear/list.js new
# id|cut|cloth color color|extras        shoes: id|kind|main second accent sole laces tread lining
import re,json
R='''mh01-gray|hoodie|jersey #8f8c92|co=#e9e6df
mh02-black|hoodie|jersey #1b1a1d|
mh04-green|knit|fleece #9ad6c8|
mh05-white|knit|fleece #dedee4|sl=fleece #8b8c99;rc=#8b8c99
mh06-blue|ziphood|jersey #2f2ba0|uc=#e9e7e2
mh10-blue|knit|fleece #143a7c|
mh11-white|knit|knit #e4e0da|
mh13-blue|ziphood|jersey #3aa6ac|uc=#1c1c20
mj01-yellow|wind|nylon #d9e67c|zc=#2a2b30
mj02-green|track|jersey #c4eaa2|zc=#3a3d42
mj04-black|track|jersey #232126|
mj06-blue|track|jersey #2f3585|sl=jersey #e9e8f0;rc=#2f3585
mj07-red|track|fleece #cc2a35|zc=#e7e4de
mj08-gray|track|fleece #343237|
mj12-orange|track|jersey #cf842f|rc=#7a4718
ms01-blue|tee|jersey #23223a|
ms02-gray|tee|jersey #f1eeea|
ms04-orange|boxy|jersey #ee6430|pr=wave
ms05-blue|tee|jersey #179a92|
ms06-blue|tee|jersey #55a9f7|
ms07-green|boxy|jersey #827a77|
ms09-blue|tee|jersey #2342b4|
ms11-green|boxy|jersey #8fe4c2|pr=comet
ms12-red|tee|bands #c42f38 #f1ece2|
mt01-red|tank|jersey #d6333a|
mt05-blue|tank|jersey #9cc4e3|
mt08-green|tank|jersey #04836f|pr=bolt
mt10-yellow|tank|jersey #d3df8f|
wh01-green|blouse|satin #0f7a63|
wh07-gray|ziphood|knit #aaa6b2|uc=#f1efea
wh08-white|hoodie|jersey #f0efee|
wh09-purple|hoodie|jersey #8a75d6|sl=jersey #cdbff2;rc=#5f4bb0
wh11-blue|hoodie|jersey #0c74c8|
wj01-red|wind|nylon #f7506f|zc=#ffffff
wj02-gray|turtle|knit #45455f|
wj04-white|blazer|wool #efeeec|uc=#1c1c20;bc=#d8d2c4
wj05-brown|trucker|cord #7a5a4c|uc=#efe6d8;bc=#c9a86a
wj06-purple|puffer|nylon #5a4590|
wj07-purple|bomber|nylon #a2417f|uc=#f3ece6;zc=#d8b25a
wj09-green|track|jersey #98e2d4|
wj10-yellow|track|jersey #e6f08e|zc=#3a3d42
wj11-blue|track|jersey #0a7bd6|
ws02-green|crop|jersey #12897b|
ws03-red|blouse|plain #952630|
ws04-green|crop|jersey #0c7a67|pr=moon
ws09-blue|crop|jersey #1a96f2|
ws10-red|crop|jersey #f5a3bd|
ws12-orange|boxy|jersey #f79c92|pr=cherry
wt01-blue|tank|jersey #0a22d6|
wt02-orange|tank|jersey #f3a955|
wt04-blue|tank|stripe #f1f1f5 #6f83d6|
wt05-purple|tank|jersey #4f3b98|
wt06-blue|tank|jersey #1292f2|
wt07-green|tank|jersey #97dfc1|
mp01-gray|jogger|jersey #9a999b|co=#f1efe9
mp03-black|jogger|jersey #232124|
mp05-blue|jogger|jersey #17409a|co=#e9e7e2
mp06-gray|chino|wool #83808d|
mp07-blue|jogger|jersey #0f8ad0|
mp08-green|cargo|canvas #1f4a34|
mp11-brown|cargo|canvas #96886f|
mp12-black|chino|wool #1f1d21|
wp01-gray|leggings|jersey #4f484a|
wp02-blue|leggings|jersey #9698d2|
wp03-blue|cargo|canvas #0d52a8|
wp04-blue|chino|satin #c3c4cb|
wp05-gray|leggings|jersey #aaa8ab|
wp06-black|leggings|jersey #201e21|
wp12-gray|leggings|jersey #5f6b6c|
wp13-orange|jogger|jersey #f9a6aa|
msh01-blue|bshorts|jersey #0a30ac|
msh02-black|bshorts|jersey #201e20|
msh04-gray|shorts|canvas #87817e|
msh09-blue|bshorts|satin #0f8bd0|
msh12-red|bshorts|bands #a3262d #f1ece2|
wsh02-gray|shorts|canvas #cfcace|
wsh07-black|bshorts|jersey #18181a|
wsh08-purple|bshorts|jersey #4f4f9a|
wsh11-blue|bshorts|jersey #35989f|
h002|adress|floral #d98aa6 #f6e3ea|
h004|adress|plain #c08f3c|
h010|adress|satin #a20a2a|
h013|kdress|rib #137c9e|
h017|adress|plain #b0647a|
h018|maxi|block #c8b79f #47606f|
h020|adress|satin #c56a90|
h021|maxi|plain #6e86ad|
h024|adress|dots #263a66 #f3efe6|
h000|adress|plain #1d1e2e|cl=#f3f0ea;rc=#f3f0ea
h056|knit|knit #efe6d4|
h057|knit|knit #7b7a78|
h059|turtle|rib #1a1716|
h064|knit|knit #9fc39a|
h065|knit|knit #14705f|
h068|knit|knit #e2709f|
h070|turtle|rib #45472c|
h071|knit|knit #cfcabb|
h074|blouse|floral #efe7de #9a5a63|
h076|knit|isle #b58f77 #f1e6d2|
h078|knit|knit #3f5b89|
h080|long|stripe #f0eae2 #6a4b72|
h084|coat|wool #c3b29c|uc=#f2efe9
h087|bomber|nylon #8c2430|uc=#efece6;rc=#5c1520
h088|coat|wool #6f6e73|uc=#1c1c20
h092|trucker|camo #6d6a4c #3d4229|uc=#1c1c20
h094|puffer|nylon #e6b522|
h095|trucker|check #9cb84e #e9edc9|uc=#f4f2ec
h097|leather|leather #c08a35|uc=#1f1d1c
h100|puffer|nylon #8b2f7a|
h103|puffer|nylon #a87a5e|
h105|coat|wool #c4a689|uc=#2a2320
h082|puffer|nylon #d887a8|
h112|jeans|denim #456da6 #9fbde0|
h117|wide|denim #7ea3c6 #c4d8ea|
h119|jeans|denim #1c2740 #4a5f8c|
h121|jeans|denim #6d7580 #aab2bd|
h122|chino|wool #1d4a40|
h124|chino|canvas #c08d35|
h125|chino|canvas #a80f2f|
h126|chino|wool #45444a|
h130|chino|canvas #cf6f83|
h132|chino|dots #262a40 #e9e6df|
h133|jeans|denim #a02a58 #d27a9d|
h135|shirt|check #8c6cab #f1ecf6|
h140|blouse|pin #f1ebe0 #8d6b4b|
h142|shirt|plain #a3c1dd|
h143|shirt|tartan #a8323f #20263a|
h151|shirt|check #33323a #8a8a96|
h153|shirt|plain #86cfae|
h155|camp|check #dfe6df #4a8f66|
h156|shirt|check #f1d9e2 #c9799b|
h157|shirt|tartan #3e5a96 #1d2742|
h158|shirt|tartan #6f8a80 #2b3a40|
h150|camp|floral #f3efe4 #c9583f|
h187|bshorts|satin #b51e4c|
h189|shorts|tartan #55545c #b23a3f|
h191|bshorts|floral #f0dedd #c25f78|
h198|shorts|canvas #bfae8e|
h200|bshorts|palm #e8d8ba #7a4d35|
h204|shorts|canvas #b99c63|
h209|shorts|canvas #69a2c8|
h197|shorts|denim #6f93b8 #b4cce2|
h213|midi|satin #6e1a29|
h214|mini|canvas #d6bb9c|
h215|mini|wool #2c2f48|
h216|midi|palm #6fae58 #2c5a34|
h217|mini|denim #7ba0c2 #c1d6e8|
h218|midi|satin #dc1c3f|
h220|mini|block #54413a #e0b05a|
h222|mini|knit #c37896|
h224|midi|dye #8fa6bf #e4c9d8|
h226|midi|satin #b3a1e0|
h227|midi|floral #8fa3ae #f3d6dd|
h229|mini|cord #8c2447|
h231|mini|camo #b0895a #4a3322|
h233|mini|leather #2c2f36|
h237|midi|floral #eee8df #6c9a5b|
h240|tee|jersey #e9eaec|
h241|tee|jersey #3a393b|
h245|tee|jersey #cfc8b4|
h254|tee|jersey #1070c4|
h257|crop|jersey #dc2b66|
h259|boxy|jersey #94698a|
h260|tee|jersey #abc0d0|
h261|tee|jersey #5d503b|'''
S='''h161|loaf|#5a2f1c - - - #2c1710
h163|heel|#8a7f86
h164|heel|#1b1b1d
h165|flat|#2e2f34
h169|slid|#1f3a66 #e9e6df
h171|flat|#b8ae9a
h173|loaf|#201e20
h174|boot|#7c2d26 #521a16
h177|low|#f1eee6 #e2dccf #b9b2a2
h179|run|#e9e6da #cfc9b8 #9a9484 #f4f2ea
h182|boot|#3b3b3f #2a2a2d
h183|boot|#6a4236 #4a2c24
h184|chel|#221e1c'''
# new shoes: our own high top in ten colors, and all the other kinds. id|kind|name|colors|shops|price
N='''n01|high|High tops, white and blue|#f3f0e9 #1f4fb8 #ff6a2a|Street,Bold color,Sport|96
n02|high|High tops, black and red|#17171a #c3202f #f1ede4|Street,Bold color|96
n03|high|High tops, cream and green|#f1ead9 #1f6b4a #d9b45a|Street,Vintage|96
n04|high|High tops, all white|#f6f4ef #eceae4 #dcd8cf|Minimal,Street|92
n05|high|High tops, all black|#19191c #101012 #2a2a2e #19191c|Minimal,Street|92
n06|high|High tops, purple and gold|#ede6f7 #6a3fc4 #f0b63a|Bold color,Street|99
n07|high|High tops, sky and pink|#eaf4fb #6db8ee #ff8fb8|Soft color,Street|96
n08|high|High tops, sand and brown|#e6d6bb #8a5a36 #3a2a20 #efe6d2|Casual,Vintage|98
n09|high|High tops, orange and black|#f4efe6 #ee6a1f #17171a|Bold color,Street|96
n10|high|High tops, silver and mint|#d9dde2 #a9b2bd #7fe0c4|Sport,Soft color|102
n11|low|Court sneakers, green ray|#f4f2ec #ece8de #2f7d5b|Casual,Minimal|78
n12|low|Court sneakers, red ray|#f4f2ec #ece8de #d23a2f|Casual,Sport|78
n13|low|Court sneakers, black|#1d1d20 #141416 #f1eee6|Minimal,Street|78
n14|low|Suede sneakers, navy|#27396a #1d2a50 #f0c14a #e9d9b8|Vintage,Denim|84
n15|low|Suede sneakers, pink|#eba3b8 #d9839d #ffffff #f3e6d2|Soft color,Casual|84
n16|run|Runners, black and lime|#26282e #4c5059 #c8ff2e #eceae4|Sport,Street|108
n17|run|Runners, blue and orange|#2a63d8 #17337a #ff8a2a #f4f2ec|Sport,Bold color|108
n18|run|Runners, lilac|#cbb9f0 #a48fe0 #ffffff #f7f5fb|Sport,Soft color|104
n19|run|Runners, gray and red|#b9bdc4 #878d97 #d8323a #f1f0ec|Sport,Casual|104
n20|boot|Work boots, wheat|#c08a48 #9a6a34 - #d9b67c|Street,Vintage|129
n21|boot|Lace-up boots, black|#1b1b1d #111113 - #2a2a2d|Street,Vintage|129
n22|chel|Ankle boots, brown|#5c3524 #2a1c17|Smart,Casual|118
n23|chel|Ankle boots, tan suede|#b98a5c #3b2a20|Casual,Vintage|118
n24|loaf|Loafers, wine|#6b1f2a|Smart,Vintage|94
n25|loaf|Loafers, green|#2c5742|Smart,Bold color|94
n26|flat|Flats, red|#c9293c|Casual,Vintage|62
n27|flat|Flats, silver|#c9ccd2|Smart,Soft color|66
n28|heel|Block heels, red|#c41f35|Smart,Bold color|88
n29|heel|Block heels, nude|#d3a98a|Smart,Soft color|88
n30|sand|Sandals, tan|#9a6238|Casual,Vintage|52
n31|sand|Sandals, black|#1f1e20|Minimal,Casual|52
n32|slid|Slides, blue and white|#2347b4 #f2efe8|Sport,Casual|34
n33|slid|Slides, pink|#f58fb4 #ffffff|Soft color,Casual|34'''
C={}
for l in R.split('\n'):
    i,c,p,x=l.split('|');q=p.split(' ');o={}
    for e in filter(None,x.split(';')):
        k,v=e.split('=',1);o[k]=v.split(' ') if k=='sl' else v
    C[i]=[c,q]+([o] if o else [])
for l in S.split('\n'):i,k,c=l.split('|');C[i]=[k,[None if x=='-' else x for x in c.split(' ')]]
import subprocess
L=json.loads(subprocess.check_output(['node','-e',"const fs=require('fs');eval(fs.readFileSync('/home/claude/work/v8/app/wear/list.js','utf8').replace('const WEARL','globalThis.WEARL'));console.log(JSON.stringify(WEARL))"]))
CN=dict(h094='Yellow puffer',h100='Purple puffer',h082='Pink puffer',h105='Camel coat',h103='Camel puffer',mh05='',h163='Grey block heels',h164='Black block heels',h169='Blue slides',h173='Black loafers',h161='Brown loafers',h174='Red lace-up boots',h182='Dark lace-up boots',h222='Pink knit skirt',h231='Camo print skirt',h220='Block print skirt',wj05='')
CN={k:v for k,v in CN.items() if v};CN['wj04-white']='White blazer';CN['wj05-brown']='Cocoa cord jacket';CN['mj01-yellow']='Lime rain jacket';CN['mj02-green']='Neon track jacket';CN['mj04-black']='Night track jacket';CN['mj07-red']='Red fleece jacket';CN['mj08-gray']='Charcoal fleece jacket';CN['mj12-orange']='Amber track jacket';CN['wj09-green']='Mint track jacket';CN['wj10-yellow']='Lime track jacket';CN['wj11-blue']='Ocean track jacket';CN['mh01-gray']='Grey hoodie';CN['wh01-green']='Emerald satin blouse';CN['ws03-red']='Wine blouse';CN['ws02-green']='Green fitted tee';CN['ws10-red']='Pink fitted tee';CN['ws09-blue']='Sky fitted tee';CN['ms12-red']='Red striped tee';CN['msh12-red']='Red striped shorts';CN['ms04-orange']='Orange wave tee';CN['ms11-green']='Mint comet tee';CN['ws04-green']='Emerald moon tee';CN['ws12-orange']='Peach cherry tee';CN['mt08-green']='Green bolt tank';CN['wj01-red']='Coral windbreaker';CN['wj07-purple']='Plum bomber';CN['wj02-gray']='Navy roll neck';CN['h245']='Sand tee';CN['h068']='Pink sweater';CN['wp12-gray']='Aqua grey leggings';CN['wp04-blue']='Silver satin trousers';CN['h095']='Lime check jacket';CN['h097']='Mustard leather jacket';CN['h018']='Mosaic long dress';CN['h013']='Teal knit dress';CN['h155']='Green check summer shirt';CN['h150']='Flower summer shirt';CN['h217']='Denim skirt';CN['h257']='Pink fitted tee'
SK={'Coat':None}
out=[]
KN={'tee':'Tee','boxy':'Tee','crop':'Tee','tank':'Tank','hoodie':'Hoodie','ziphood':'Hoodie','knit':'Knit','turtle':'Knit','long':'Knit','track':'Jacket','wind':'Jacket','bomber':'Jacket','trucker':'Jacket','leather':'Jacket','puffer':'Coat','coat':'Coat','blazer':'Blazer','shirt':'Shirt','camp':'Shirt','polo':'Shirt','blouse':'Blouse','kurta':'Shirt','jeans':'Pants','wide':'Pants','cargo':'Pants','chino':'Pants','jogger':'Joggers','leggings':'Leggings','shorts':'Shorts','bshorts':'Shorts','mini':'Skirt','midi':'Skirt'}
for x in L:
    i=x['id'];c=C.get(i)
    if c:
        x['w3']=c;main=next((q for q in c[1][1 if x['part']!='shoe' else 0:] if q),None);x['c']=main
        if x['part']!='shoe':x['w']=1
    if i in CN:x['n']=CN[i]
    for k in('pk','len','st'):x.pop(k,None)
    out.append(x)
# more clothes that were missing. id|cut|name|cloth colors|extras|shops|price|who
M='''n40|trucker|Blue denim jacket|denim #345a8c #8fb0dc|uc=#ece9e2|Denim,Vintage|89|
n41|trucker|Black denim jacket|denim #1c1c20 #4a4b52|uc=#ece9e2|Denim,Street|89|
n42|trucker|Light denim jacket|denim #93b4d2 #cfdeec|uc=#1c1c20|Denim,Casual|89|
n43|leather|Black leather jacket|leather #1c1b1d|uc=#efece6|Street,Vintage|189|
n44|leather|Brown leather jacket|leather #5e3822|uc=#22201f|Vintage,Smart|189|
n45|polo|Striped polo|bands #1f3d6b #ece8dd||Casual,Stripes|39|m
n46|polo|White polo|jersey #f2f0ea||Minimal,Smart|36|m
n47|polo|Green polo|jersey #22543f|cl=#f2efe6;rc=#f2efe6|Casual,Vintage|36|m
n48|kurta|Cream kurta|plain #f1ece0||Smart,Minimal|64|m
n49|kurta|Blue kurta|plain #41659f||Smart,Bold color|64|m
n50|blazer|Night blazer|wool #252732|uc=#f2efe9|Smart,Minimal|149|
n51|blazer|Pink blazer|wool #dd8299|uc=#f4efe9|Smart,Soft color|149|w
n52|coat|Long black coat|wool #202125|uc=#efece6|Smart,Minimal|179|
n53|wide|Wide black jeans|denim #1c1d21 #46474d||Street,Denim|64|
n54|wide|Wide blue jeans|denim #3d6299 #8fb0dc||Denim,Street|64|
n55|boxy|Slow days tee|jersey #f2efe7|pr=sun|Print,Casual|28|
n56|boxy|Bolt tee|jersey #19191d|pr=bolt|Print,Street|28|
n57|boxy|Flower tee|jersey #f3c9d5|pr=flower|Print,Soft color|28|
n58|maxi|Olive long dress|plain #72804c||Casual,Minimal|79|w
n59|kdress|Sand knit dress|rib #bda98e||Knit,Minimal|72|w
n60|jeans|Black jeans|denim #17181b #3a3b40||Denim,Minimal|59|
n61|long|Forest long sleeve|jersey #2b4b43||Casual,Minimal|29|
n62|wind|Blue windbreaker|nylon #2347b4|zc=#e9ebef|Sport,Bold color|79|'''
for l in M.split('\n'):
    i,k,n,c,x,s,p,g=l.split('|');q=c.split(' ');o={}
    for e in filter(None,x.split(';')):a_,b_=e.split('=',1);o[a_]=b_
    out.append(dict(id=i,n=n,k=KN.get(k) or 'Dress',part='bot' if k in('wide','jeans') else 'dress' if k in('maxi','kdress') else 'top',c=q[1],g=g,s=s.split(','),pr=int(p),w=1,w3=[k,q]+([o] if o else [])))
sh=[x for x in out if x['part']=='shoe']
for l in N.split('\n'):
    i,k,n,c,s,p=l.split('|');cs=[None if q=='-' else q for q in c.split(' ')];out.append(dict(id=i,n=n,k='Shoes',part='shoe',c=cs[1] if k=='high' and cs[1] else cs[0],g='',s=s.split(','),pr=int(p),w3=[k,cs]))
miss=[x['id'] for x in out if not x.get('w3') and x['k']!='Hat'];print('without a cut:',miss)
json.dump(out,open('/home/claude/work/v9/tools/list9.json','w'))
print(len(out),'pieces',{k:sum(1 for x in out if (x.get('w3') or ['-'])[0]==k) for k in sorted({(x.get('w3') or ['-'])[0] for x in out})})
