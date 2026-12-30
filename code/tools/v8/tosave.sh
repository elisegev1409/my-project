#!/bin/bash
# copies the app, the tools and the tests into the repo (without test pages)
W=/home/claude/work/v8; R=/home/claude/my-project/code
rm -rf $R/app; mkdir -p $R/app $R/tools/v8 $R/tests; cd $W/app && tar --exclude=./w.html --exclude=./c.html --exclude=./_t -cf - . | (cd $R/app && tar xf -)
cp $W/tools/*.py $W/tools/*.sh $W/tools/*.mjs $R/tools/v8/ 2>/dev/null; mkdir -p $R/tools/v8/chk; cp $W/tools/chk/names.mjs $R/tools/v8/chk/
find $R/app -type f | wc -l; du -sh $R/app
