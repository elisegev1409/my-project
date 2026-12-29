#!/bin/bash
# studio photos, small copies for tests: lt.sh mh01-gray wj06-blue ...
L=/home/claude/assets/luma/magento2-sample-data-2.4-develop/pub/media/catalog/product
for f in "$@"; do for s in main back; do [ -f $L/${f:0:1}/${f:1:1}/${f}_$s.jpg ] && python3 -c "
from PIL import Image
im=Image.open('$L/${f:0:1}/${f:1:1}/${f}_$s.jpg').convert('RGB');im.thumbnail((900,1100));im.save('/home/claude/work/v6/app/_t/${f}_$s.jpg',quality=88)"; done; done
