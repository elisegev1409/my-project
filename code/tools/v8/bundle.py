# makes the folder that goes online: the same app, with the many small scripts and styles put together into a few files
import re,os,shutil,hashlib
A='/home/claude/work/v8/app/';D='/home/claude/work/v8/dist/'
if os.path.isdir(D):shutil.rmtree(D)
shutil.copytree(A,D,ignore=lambda d,f:[x for x in f if x in('w.html','c.html','__pycache__')])
s=open(A+'index.html').read();tags=re.findall(r'<script src="([^"]+)"></script>',s)
keep={'three-bundle.js'};groups=[];cur=[];size=0
for t in tags:
    if t in keep:continue
    n=os.path.getsize(A+t)
    if cur and size+n>420000:groups.append(cur);cur=[];size=0
    cur.append(t);size+=n
groups.append(cur);first=True;out=s
for i,g in enumerate(groups):
    name=f'a{i}.js';open(D+name,'w').write('\n;\n'.join(open(A+t).read() for t in g))
    for j,t in enumerate(g):
        out=out.replace(f'<script src="{t}"></script>',f'<script src="{name}"></script>' if j==0 else '',1);os.remove(D+t)
css=re.findall(r'<link rel="?stylesheet"? href="?([^">]+)"?[^>]*>',out);print('styles',css)
if css:
    open(D+'app.css','w').write('\n'.join(open(A+c).read() for c in css))
    for k,c in enumerate(css):
        m=re.search(r'<link rel="?stylesheet"? href="?'+re.escape(c)+r'"?[^>]*>',out).group(0);out=out.replace(m,'<link rel="stylesheet" href="app.css">' if k==0 else '',1);os.remove(D+c)
open(D+'index.html','w').write(out);n=sum(len(f) for _,_,f in os.walk(D));print(len(tags),'scripts ->',len(groups)+1,',',n,'files',round(sum(os.path.getsize(os.path.join(d,x)) for d,_,f in os.walk(D) for x in f)/1e6,1),'MB')
