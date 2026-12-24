#!/bin/bash
# Rebuild the walk test. $1 = BVH take 40_10, $2 = python with numpy, scipy, scikit-image, $3 = scratch folder
set -e; cd "$(dirname "$0")"; $2 motion.py "$1"; $2 qa.py; L=$($2 expo.py)
for k in 0 1 2 3; do OMP_NUM_THREADS=1 $2 figure.py $(echo $L | tr ',' '\n' | awk "NR%4==$k" | paste -sd,) 1 600 $3/d$k.json & done; wait
$2 assemble.py $3; node bg.cjs; node render.mjs film.html; node review.mjs film.html
