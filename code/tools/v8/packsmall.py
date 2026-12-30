# puts the small pictures of a person (n1, i1, m, a) into the person's own file, so the app has fewer files. safe to run twice
import base64,os,re,sys
P=sys.argv[1] if len(sys.argv)>1 else '/home/claude/work/v6/app/people';n=0
for i in range(21):
    f=f'{P}/{i}.js';s=open(f).read();s=re.sub(r"\n;\(window\.SMT.*",'',s,flags=re.S);o=[]
    for k in('n1','i1','m','a'):
        w=f'{P}/{i}_{k}.webp'
        if os.path.exists(w):o.append(f"{k}:'{base64.b64encode(open(w,'rb').read()).decode()}'")
    if not o:continue
    open(f,'w').write(s.rstrip()+f"\n;(window.SMT??={{}})[{i}]={{{','.join(o)}}};\n")
    for k in('n1','i1','m','a'):
        w=f'{P}/{i}_{k}.webp'
        if os.path.exists(w):os.remove(w);n+=1
print(n,'files packed')
