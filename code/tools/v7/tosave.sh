#!/bin/bash
# copies the app, the tools and the tests into the repo (without test pages)
A=/home/claude/work/v7/app; R=/home/claude/my-project/code
rm -rf $R/app; mkdir -p $R/app $R/tools/v7 $R/tests; cd $A && tar --exclude=./w.html --exclude=./c.html --exclude=./_t -cf - . | (cd $R/app && tar xf -)
cp /home/claude/work/v7/tools/*.py /home/claude/work/v7/tools/*.sh $R/tools/v7/ 2>/dev/null; find $R/app -type f | wc -l; du -sh $R/app
