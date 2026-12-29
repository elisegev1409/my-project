import json,math,re,unicodedata
G=json.load(open('geo.json'));M=json.load(open('matched.json'));L={l.split('\t')[0][:-4]:l.split('\t') for l in open('list.tsv')}
src=open('/home/claude/work/v7/app/data.js').read();i=src.index('const CITY=')+11;C=json.loads(src[i:src.index('];',i)+1].replace("'",'"').replace(',-.',',-0.').replace(',.',',0.').replace('[.','[0.'))
def km(a,b,c,d):
    x=math.radians(d-b)*math.cos(math.radians((a+c)/2));return math.hypot(x,math.radians(c-a))*6371
FAM=set('Florence,Porto,Dublin,Edinburgh,Zürich,Bern,Basel,Salzburg,Innsbruck,Bruges,Gent,Antwerpen,Nice,Bordeaux,Strasbourg,Lyon,Marseille,Toulouse,Nantes,Lille,Cannes,Kyoto,Granada,Sevilla,Valencia,Bilbao,Palma,Granada,Málaga,San Sebastián,Bologna,Verona,Pisa,Siena,Venezia,Trieste,Genova,Palermo,Catania,Bari,Reykjavík,Tallinn,Riga,Vilnius,Ljubljana,Zagreb,Split,Dubrovnik,Sarajevo,Kraków,Gdańsk,Bratislava,Oslo,Bergen,Göteborg,Malmö,Aarhus,Luxembourg,Monaco,Valletta,Nicosia,Limassol,Larnaca,Cartagena,Cusco,Honolulu,Savannah,Charleston,New Orleans,Santa Barbara,Pasadena,Boulder,Portland,Salt Lake City,Québec,Halifax,Victoria,Wellington,Queenstown,Hobart,Canberra,Gold Coast,Marrakesh,Essaouira,Fès,Tangier,Zanzibar,Windhoek,Kigali,Kampala,Lusaka,Harare,Gaborone,Muscat,Kuwait City,Manama,Sharjah,Abu Dhabi,Al Ain,Hoi An,Hue,Da Nang,Chiang Mai,Phuket,Luang Prabang,Vientiane,Phnom Penh,Siem Reap,Macau,Jaipur,Udaipur,Agra,Varanasi,Goa,Kochi,Tbilisi,Yerevan,Baku,Batumi,Samarkand,Tashkent,Almaty,Astana'.split(','))
ok=[(G[k],m,f) for k,n,m,f in M if m>250];ok.sort(key=lambda x:-(x[0]['p']*(30 if x[0]['c']=='IL' else 8 if x[0]['n'] in FAM else 1)))
S=[];per={}
for g,m,f in ok:
    if any(km(g['la'],g['lo'],c[7],c[8])<4.2 for c in C if c[0]!='Cape Town'):continue
    if any(abs(g['la']-s['la'])<.05 and km(g['la'],g['lo'],s['la'],s['lo'])<3.2 for s in S):continue
    lim={'CN':45,'IN':75,'RU':55,'US':150,'BR':60,'JP':60,'MX':45,'TR':45}.get(g['c'],60)
    if per.get(g['c'],0)>=lim:continue
    if m<330 and g['c']!='IL':continue
    per[g['c']]=per.get(g['c'],0)+1;S.append({**g,'m':m,'f':f})
json.dump(S,open('sel.json','w'),ensure_ascii=False);print(len(S));
for n in(300,600,900,1200,1500,1800):
    if n<len(S):print(n,S[n-1]['n'],S[n-1]['p'])
print(sum(1 for s in S if s['p']>=200000),'over 200,000 people');print(sorted(per.items(),key=lambda x:-x[1])[:30]);print([s['n'] for s in S if s['c']=='IL'])
