#!/bin/bash
# draws every pose of the opening. $1 python, $2 folder of BVH takes, $3 scratch folder
cd "$(dirname "$0")"; $1 choreo.py $2 || exit 1; mkdir -p $3; rm -f $3/d*.json; export OMP_NUM_THREADS=1
python3 - > $3/jobs <<'P'
CH=[0,12,24,34,44];O=['blazer','kurta','sweater','shirt','silk']
J=[('m_A.json',f"{f}:{O[max(i for i,c in enumerate(CH) if c<=f)]}") for f in range(0,162,2)]
J+=[('m_B.json',f"{f}:{'shirt' if f<30 else 'blazer'}") for f in range(8,146,2)]
J+=[('m_boss.json',f"{f}:boss") for f in range(8,116,2)]+[('m_sis.json',f"{f}:sister") for f in range(0,28,2)]
J+=[('m_sis.json',g) for g in('gran:0:0.3:0:smile','gran:0.8:0.25:18:smile','gran:-0.8:0.25:-18:smile','gran:0:1:0:smile','gran:0:0.45:8:smile')]
by={}
for i,(m,k) in enumerate(J):by.setdefault((m,i%4),[]).append(k)
for w in range(4):print('|'.join(f"{m}={','.join(v)}" for (m,q),v in by.items() if q==w))
P
w=0;while read -r l;do ( IFS='|';n=0;for j in $l;do MOTION=${j%%=*} $1 figure.py "${j#*=}" 1 600 $3/d${w}_$n.${j%%=*};n=$((n+1));done ) > $3/log$w 2>&1 & w=$((w+1));done < $3/jobs;wait;echo done > $3/finished
