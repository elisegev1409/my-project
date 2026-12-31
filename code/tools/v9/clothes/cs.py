# contact sheet: python3 cs.py out.png w name name ...
import sys;from PIL import Image,ImageDraw
out,cols=sys.argv[1],int(sys.argv[2]);a=[];
for k in sys.argv[3:]:
    try:a.append((k,Image.open(f'/home/claude/work/v9/s/g_{k}.png').convert('RGB')))
    except Exception as e:print(k,e)
W,H=max(i.width for _,i in a),max(i.height for _,i in a);r=(len(a)+cols-1)//cols;s=Image.new('RGB',(cols*W,r*H),(255,255,255));d=ImageDraw.Draw(s)
for n,(k,i) in enumerate(a):s.paste(i,(n%cols*W,n//cols*H));d.text((n%cols*W+6,n//cols*H+4),k,fill=(0,0,0))
m=2000/max(s.size);s=s.resize((int(s.width*m),int(s.height*m)),Image.LANCZOS) if m<1 else s;s.save(out);print(s.size)
