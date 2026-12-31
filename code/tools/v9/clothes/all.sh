# sews and packs everything, one after the other
cd /home/claude/work/v9/g9
M="long,knit,turtle,ziphood,track,wind,trucker,puffer,leather,blazer,coat,camp,polo,tank,blouse,kurta,kdress,boxy,crop,jeans,cargo,jogger,chino,shorts,bshorts,leggings,under"
F="tee,boxy,long,knit,turtle,ziphood,track,wind,bomber,trucker,puffer,leather,blazer,coat,shirt,camp,polo,tank,kurta,kdress,jeans,cargo,jogger,chino,shorts,bshorts,leggings,under"
for k in ${M//,/ }; do python3 run.py male $k; python3 exp.py male $k; done
for k in ${F//,/ }; do python3 run.py female $k; python3 exp.py female $k; done
python3 exp.py male tee,shirt,wide; python3 exp.py female crop,wide,blouse,hoodie
echo READY
