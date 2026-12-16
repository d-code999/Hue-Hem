#!/usr/bin/env bash
set -e
cd /home/user/parenting/puppet/out
printf "file 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\nfile 'p4.mp4'\n" > list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i list.txt -c copy picture.mp4
B=/home/user/parenting/ep01final/build
ffmpeg -loglevel error -y -i picture.mp4 -i $B/mix.wav -vf "vignette=PI/6,noise=alls=3:allf=t,ass=$B/ov.ass:fontsdir=/home/user/parenting/skill/bete-ki-parvarish-episode-maker/assets/fonts,fade=t=in:st=0:d=0.8,format=yuv420p" \
  -c:v libx264 -preset medium -crf 19 -c:a aac -b:a 192k -shortest -movflags +faststart /home/user/parenting/Bete_Ki_Parvarish_Ep01_Na_Puppet.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 /home/user/parenting/Bete_Ki_Parvarish_Ep01_Na_Puppet.mp4
