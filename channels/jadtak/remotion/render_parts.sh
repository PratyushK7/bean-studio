#!/bin/sh
# renders a Jad Tak video in 4 muted parts (a finished part is kept, so a restart resumes), the sound once, then joins them
# usage: sh render_parts.sh <slug> <vN>   (from anywhere; in the background with the 2-hour limit) -> cut/final-<vN>.mp4
# Added 25 Dec 2026 after a T3 restart killed a whole render at frame 4,115: each finished part is kept, so a rerun resumes.
set -e
SLUG=$1; V=${2:-v1}; cd "$(dirname "$0")"
OUT=../videos/$SLUG/cut; P=$OUT/parts-$V; mkdir -p $P
TOTAL=$(node -e "console.log(require('./public/'+process.argv[1]+'/timeline.json').total)" $SLUG); N=4; STEP=$(( (TOTAL + N - 1) / N ))
for k in 0 1 2 3; do
  a=$(( k * STEP )); b=$(( a + STEP - 1 )); [ $b -ge $TOTAL ] && b=$(( TOTAL - 1 ))
  f=$P/part$k.mp4
  if [ -s $f.done ]; then echo "part $k already done"; continue; fi
  echo "part $k: frames $a-$b"
  npx remotion render src/index.ts $SLUG $f --frames=$a-$b --muted --log=error
  echo ok > $f.done
done
if [ ! -s $P/audio.done ]; then
  echo "audio"
  npx remotion render src/index.ts $SLUG $P/audio.m4a --codec=aac --log=error
  echo ok > $P/audio.done
fi
: > $P/list.txt
for k in 0 1 2 3; do echo "file 'part$k.mp4'" >> $P/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i $P/list.txt -c copy $P/video.mp4
ffmpeg -v error -y -i $P/video.mp4 -i $P/audio.m4a -map 0:v -map 1:a -c copy -movflags +faststart $OUT/final-$V.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,nb_frames -of compact $OUT/final-$V.mp4
echo "all done"
