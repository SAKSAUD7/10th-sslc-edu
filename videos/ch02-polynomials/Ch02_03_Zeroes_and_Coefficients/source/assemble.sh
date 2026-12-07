# usage: assemble.sh WORKDIR N OUTNAME
set -e
D=$1; N=$2; NAME=$3
OUT=$D/final; mkdir -p $OUT
: > $OUT/list.txt
for i in $(seq 1 $N); do
  v=$(find $D/hq -name "S$i.mp4" | head -1)
  vd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $v)
  ffmpeg -y -v error -i $v -i $D/audio/s$i.wav -filter_complex "[1:a]aresample=48000,apad[a]" -map 0:v -map "[a]" -t $vd -c:v copy -c:a aac -b:a 192k -ar 48000 $OUT/seg$i.mp4
  echo "file '$OUT/seg$i.mp4'" >> $OUT/list.txt
done
ffmpeg -y -v error -f concat -safe 0 -i $OUT/list.txt -c copy $OUT/joined.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT/joined.mp4)
python3 /tmp/ace/pad.py $D/audio/pad.wav $(python3 -c "print($DUR+2)")
ffmpeg -y -v error -i $OUT/joined.mp4 -i $D/audio/pad.wav -filter_complex \
 "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11[v];[1:a]volume=0.07,afade=t=out:st=$(python3 -c "print($DUR-4)"):d=4[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]" \
 -map 0:v -map "[a]" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $DUR $OUT/$NAME.mp4
ffprobe -v error -show_entries format=duration,size -of compact $OUT/$NAME.mp4
