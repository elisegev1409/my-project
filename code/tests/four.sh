#!/bin/bash
# four pictures next to each other: four.sh out a b c d
cd /home/claude/work/v6/s; o=$1; shift; python3 -c "
from PIL import Image;import sys
a=[Image.open(f+'.png').convert('RGB') for f in sys.argv[2:]];w,h=a[0].size;n=2 if len(a)>1 else 1;o=Image.new('RGB',(w*n,h*((len(a)+1)//2)));[o.paste(x,((i%2)*w,(i//2)*h)) for i,x in enumerate(a)];o.save(sys.argv[1]+'.png')" $o "$@"
