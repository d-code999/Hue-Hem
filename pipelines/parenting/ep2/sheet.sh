#!/bin/bash
# usage: sheet.sh out.jpg t1,t2,...
T=$2; node snap.js $T 640 $LG | grep -E "ERR|C " ; IFS=',' read -ra A <<< "$T"; args=(); f=""; n=${#A[@]}
for i in "${!A[@]}"; do args+=(-i snap_${A[$i]}.png); f+="[$i]drawtext=text='${A[$i]}':x=8:y=8:fontsize=22:fontcolor=yellow[v$i];"; done
cols=4; rows=$(( (n+cols-1)/cols )); lay=""; for i in $(seq 0 $((n-1))); do lay+="[v$i]"; done
xs=""; for i in $(seq 0 $((n-1))); do c=$((i%cols)); r=$((i/cols)); xs+="$((c*640))_$((r*360))|"; done
ffmpeg -loglevel error -y "${args[@]}" -filter_complex "${f}${lay}xstack=inputs=$n:layout=${xs%|}:fill=black" $1
