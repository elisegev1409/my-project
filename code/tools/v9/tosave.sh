#!/bin/bash
# copies the app, the tools and the tests into the repo (without test pages)
W=/home/claude/work/v9; R=/home/claude/my-project/code; D=$R/tools/v9
rm -rf $R/app; mkdir -p $R/app $D/clothes $D/chk $R/tests; cd $W/app && tar --exclude=./w.html --exclude=./c.html --exclude=./_t -cf - . | (cd $R/app && tar xf -)
# only what is new or changed since version 8
for f in $W/tools/*.py $W/tools/*.sh $W/tools/*.mjs $W/tools/*.json; do b=$(basename $f); cmp -s $f $R/tools/v8/$b || cp $f $D/; done; cp $W/tools/bundle.py $D/
cp $W/names2.py $D/chk/names.py
for f in garms gar sim run exp shoe skin fitb mh cs sl ser rend chk; do cp $W/g9/$f.py $D/clothes/; done; cp $W/g9/all.sh $W/g9/again.sh $D/clothes/
find $R/app -type f | wc -l; du -sh $R/app $D
