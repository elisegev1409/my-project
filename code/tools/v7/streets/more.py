import json,math,struct,subprocess,os
G=json.load(open('geo.json'));M=json.load(open('matched.json'));S=json.load(open('sel.json'))
L=[l.rstrip('\n').split('\t') for l in open('list.tsv')]
for x in L:x[5:]=[float(v) for v in x[5:9]];x[4]=int(x[4])
have={(s['n'],s['c'],round(s['la'],2)) for s in S};out=[]
for k,g in enumerate(G):
    if g['p']<300000 and g['c']!='IL':continue
    if (g['n'],g['c'],round(g['la'],2)) in have:continue
    r=[x for x in L if x[5]-.02<=g['la']<=x[7]+.02 and x[6]-.02<=g['lo']<=x[8]+.02];r.sort(key=lambda x:-x[4]);best=(0,'')
    for x in r[:4]:
        o=f'x/more.bin';subprocess.run(['./cut','d/'+x[0],str(g['la']),str(g['lo']),'2000',o],stdout=subprocess.DEVNULL)
        try:n,m=struct.unpack('<ii',open(o,'rb').read(8))
        except Exception:continue
        if m>best[0]:best=(m,x[0],x[1][:40])
    if best[0]>250:out.append((g['p'],g['n'],g['c'],k,*best));print(out[-1],flush=True)
json.dump(out,open('more.json','w'),ensure_ascii=False);print(len(out))
