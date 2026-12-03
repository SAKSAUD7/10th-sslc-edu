set -e
cd /tmp/ap
OUT=/tmp/ap/final; mkdir -p $OUT
: > $OUT/list.txt
for i in 1 2 3 4 5 6 7 8; do
  v=$(find /tmp/ap/hq -name "S$i.mp4" | head -1)
  vd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $v)
  # pad narration to exact video length
  ffmpeg -y -v error -i $v -i audio/s$i.wav -filter_complex "[1:a]aresample=48000,apad[a]" -map 0:v -map "[a]" -t $vd -c:v copy -c:a aac -b:a 192k -ar 48000 $OUT/seg$i.mp4
  echo "file '$OUT/seg$i.mp4'" >> $OUT/list.txt
done
ffmpeg -y -v error -f concat -safe 0 -i $OUT/list.txt -c copy $OUT/joined.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT/joined.mp4)
ffmpeg -y -v error -i $OUT/joined.mp4 -i audio/pad.wav -filter_complex \
 "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11[v];[1:a]volume=0.07,afade=t=out:st=$(python3 -c "print($D-4)"):d=4[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]" \
 -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $D $OUT/AP01.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact $OUT/AP01.mp4
