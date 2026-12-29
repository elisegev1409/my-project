# puts the extra cities into files of about thirty neighbours each, and writes the list of all cities for the app
import json,os,re,sys,glob,unicodedata,subprocess
S=json.load(open('/tmp/streets/sel.json'));APP='/home/claude/work/v7/app/';OUT='/tmp/streets/packed/';NEED=int(sys.argv[1]) if len(sys.argv)>1 else 982;NF=int(sys.argv[2]) if len(sys.argv)>2 else 33
FIX={'Rishon LeẔiyyon':'Rishon LeZion','Petaẖ Tiqwa':'Petah Tikva','H̱olon':'Holon','Reẖovot':'Rehovot','Bet Shemesh':'Beit Shemesh','Qiryat Moẕqin':'Kiryat Motzkin','Camayenne':'Conakry','Tai’an':'Tai’an','Frankfurt am Main':'Frankfurt','Washington, D. C.':'Washington','Washington, D.C.':'Washington','Heroica Matamoros':'Matamoros','Nuremberg':'Nuremberg','Nizhniy Novgorod':'Nizhny Novgorod'}
RG={'Middle East':'IL LB JO SY PS TR AE QA KW BH OM SA YE IQ IR CY EG','Europe':'AL AD AT BY BE BA BG HR CZ DK EE FI FR DE GI GR HU IS IE IT LV LI LT LU MT MD MC ME NL MK NO PL PT RO RU SM RS SK SI ES SE CH UA GB XK IM JE','North America':'US CA MX CU DO HT JM PR GT HN SV NI CR PA BS TT BB MQ GP BM CW AW','South America':'AR BO BR CL CO EC GY PY PE SR UY VE GF','Oceania':'AU NZ FJ PG NC PF'}
AS='CN JP KR KP TW HK MO MN IN PK BD LK NP BT MV AF KZ UZ TM KG TJ AM AZ GE TH VN LA KH MY SG ID PH MM BN TL'.split()
reg=lambda c:next((r for r,l in RG.items() if c in l.split()),'Asia' if c in AS else 'Africa')
K=[];Z={}
MAIN={'Mumbai','Istanbul','Tokyo','London','Paris','Berlin','Sydney','Lagos','Nairobi','Seoul','Bangkok','Jakarta','Tel Aviv','Cape Town','Mexico City','São Paulo','New York','New York City','Los Angeles'};N0=1881
for k in [*range(N0,len(S)),*range(N0)]:
    if S[k]['n'] in MAIN:continue
    f=OUT+f'{k}.txt'
    if len(K)<NEED and os.path.exists(f) and os.path.getsize(f)>5200:K.append(k)
print(len(K),'cities',round(sum(os.path.getsize(OUT+f'{k}.txt') for k in K)/1e6,1),'MB')
# neighbours together
K.sort(key=lambda k:(reg(S[k]['c']),S[k]['c'],round(S[k]['lo']/6),S[k]['la']));tot=sum(os.path.getsize(OUT+f'{k}.txt') for k in K);lim=tot/NF
for f in glob.glob(APP+'people/x[0-9]*.js'):os.remove(f)
fi=0;cur=[];sz=0;L=[];done=0
def flush():
    global fi,cur,sz
    if not cur:return
    open(f'{APP}people/x{fi}.js','w').write('// streets: © OpenStreetMap contributors, ODbL\n'+'\n'.join(f"PACK['x{fi}_{j}']='{open(OUT+f'{k}.txt').read()}'" for j,k in enumerate(cur)));fi+=1;cur=[];sz=0
tzs=[];cc={}
for k in K:
    n=os.path.getsize(OUT+f'{k}.txt')
    if sz+n/2>lim*(1) and fi<NF-1:flush()
    g=S[k];nm=unicodedata.normalize('NFC',FIX.get(g['n'],g['n']));nm=nm.replace('|',' ')
    if g['tz'] not in tzs:tzs.append(g['tz'])
    cc[g['c']]=g['cn'].replace(' (Burma)','').replace('Hong Kong SAR China','Hong Kong').replace('Macao SAR China','Macao');L.append((g['p'],f"{nm}|{g['c']}|{g['la']:.4f}|{g['lo']:.4f}|{round(g['p']/1000)}|{tzs.index(g['tz'])}|{fi}_{len(cur)}"));cur.append(k);sz+=n
flush();L.sort(key=lambda x:-x[0])
js="// more cities with all their real streets. names, countries, people and time zones: GeoNames (CC BY 4.0), streets: OpenStreetMap (ODbL)\n// name | country | latitude | longitude | thousand people | time zone | where the streets are\nconst XCC="+json.dumps(cc,ensure_ascii=False,separators=(',',':'))+",XTZ="+json.dumps(tzs,separators=(',',':'))+",XRG="+json.dumps({c:reg(c) for c in cc},separators=(',',':'))+",XC=`"+'\n'.join(l for _,l in L)+"`;\n"
js+='''// an extra city gets a number with a half, 1000.5 and up. lists over the 18 main cities don't see it, everything that asks for one city does
const XCITY=XC.split('\\n').map((l,k)=>{const[n,c,la,lo,p,z,key]=l.split('|'),i=1000.5+k,a=[n,XCC[c],+la,+lo,Math.max(6,Math.min(80,Math.round(Math.sqrt(+p)*.9))),XTZ[+z],XRG[c],+la,+lo];a.key='x'+key;a.x=1;a.cc=c;a.pop=+p*1000;CITY[i]=a;return i}),isX=i=>i>=1000;
'''
open(APP+'cities.js','w').write(js);print(fi,'files',len(js)//1024,'KB list');subprocess.run('ls -la '+APP+'people/x[0-9]*.js | awk \'{s+=$5} END {print NR,s/1e6" MB"}\'',shell=True)
