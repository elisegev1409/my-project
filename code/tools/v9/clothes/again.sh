# when everything is sewn, pack everything once more with the newest look
while ! grep -q READY /tmp/all.log; do sleep 5; done
cd /home/claude/work/v9/g9; nice -n 12 python3 exp.py male all; nice -n 12 python3 exp.py female all; echo PACKED
