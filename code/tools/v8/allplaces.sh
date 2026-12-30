cd /home/claude/work/v5/tools
rm -f /home/claude/work/v5/places/*_520.png /home/claude/work/v5/places/*_300.png /home/claude/work/v5/places/*_560.png
for n in garden hall runway arena street terrace ocean closet night pitch studio; do nice -n 3 python3 scenes.py $n 1800 40 pic led env; python3 light5.py $n; done
nice -n 3 python3 scenes.py bedroom 1100 56 pic led env duvet; python3 light5.py bedroom
nice -n 3 python3 scenes.py plaza 1150 40 pic led env; python3 light5.py plaza
