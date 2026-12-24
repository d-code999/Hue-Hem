#!/bin/bash
# $1 python, $2 folder holding the jobs file. Four at once; a finished batch is never drawn twice.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1; rm -f $2/finished; w=0
while read -r l;do ( IFS='|';for j in $l;do m=${j%%=*};h=$(echo "$j" | md5sum | cut -c1-10);o=$2/$h.$m;[ -s $o ] || { MOTION=$m $1 figure.py "${j#*=}" 1 600 $o.part && mv $o.part $o; };done ) > $2/log$w 2>&1 & w=$((w+1));done < $2/jobs;wait;echo done > $2/finished
