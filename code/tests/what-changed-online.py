import json,hashlib,os,sys,glob
f=sorted(glob.glob('/tmp/claude-tool-results/*/*.json'),key=os.path.getmtime)[-1] if len(sys.argv)<2 else sys.argv[1]
t=json.load(open(f))[0]['text'];d=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
live={x['path']:x for x in d['files']};D='../dist'
loc={}
for r,_,fs in os.walk(D):
    for n in fs:
        p=os.path.join(r,n);loc[os.path.relpath(p,D)]=hashlib.sha256(open(p,'rb').read()).hexdigest()
new=[p for p in loc if p not in live];ch=[p for p in loc if p in live and live[p].get('sha256')!=loc[p]];gone=[p for p in live if p not in loc];same=[p for p in loc if p in live and live[p].get('sha256')==loc[p]]
sz=lambda l:sum(os.path.getsize(f'{D}/{p}') for p in l)/1e6
print('live',len(live),'local',len(loc),'new',len(new),round(sz(new),1),'MB changed',len(ch),round(sz(ch),1),'MB same',len(same),'gone',len(gone))
json.dump({'new':sorted(new),'ch':sorted(ch),'gone':sorted(gone)},open('/tmp/cmp.json','w'))
import collections
print('new',collections.Counter(p.split('/')[0] if '/' in p else p for p in new).most_common(30));print('changed',collections.Counter(p.split('/')[0] if '/' in p else p for p in ch).most_common(30));print('gone',collections.Counter(p.split('/')[0] if '/' in p else p for p in gone).most_common(100))
