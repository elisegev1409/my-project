import json,subprocess,struct,os,sys
from concurrent.futures import ThreadPoolExecutor
G=json.load(open('geo.json'));L=[l.rstrip('\n').split('\t') for l in open('list.tsv')]
for x in L:x[5:]=[float(v) for v in x[5:9]];x[3]=int(x[3]);x[4]=int(x[4])
J=[]
for k,g in enumerate(G):
    r=[x for x in L if x[5]<=g['la']<=x[7] and x[6]<=g['lo']<=x[8]]
    r.sort(key=lambda x:(x[7]-x[5])*(x[8]-x[6]))
    if r:J.append((k,g,[x[0] for x in r[:3]]))
print(len(J),'with a street file',flush=True)
def go(j):
    k,g,f=j;best=None
    for q in f[:2]:
        o=f'x/{k}_{q[:-4]}.bin';subprocess.run(['./cut','d/'+q,str(g['la']),str(g['lo']),'2000',o],stdout=subprocess.DEVNULL)
        try:n,m=struct.unpack('<ii',open(o,'rb').read(8))
        except Exception:continue
        if best is None or m>best[1]:
            if best:os.remove(best[2])
            best=(n,m,o)
        else:os.remove(o)
    return (k,best)
with ThreadPoolExecutor(2) as ex:R=[r for r in ex.map(go,J) if r[1]]
json.dump([[k,*b] for k,b in R],open('matched.json','w'));import collections
print(len(R),'cut');ok=[(k,b) for k,b in R if b[1]>250];print(len(ok),'with more than 250 streets in the middle');print(collections.Counter(G[k]['cn'] for k,_ in ok).most_common(40))
