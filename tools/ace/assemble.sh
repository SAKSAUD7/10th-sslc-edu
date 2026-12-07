# usage: assemble.sh <dir> <out.mp4> <parts...>
set -e
D=$1; OUT=$2; shift 2
W=$D/build; mkdir -p $W
: > $W/list.txt
for s in "$@"; do
  v=$(find $D/hq -name "$s.mp4" -path "*1080p30*" -printf "%T@ %p\n" | sort -nr | head -1 | cut -d" " -f2)
  # normalise each part: ensure audio stream exists, 48k stereo
  ffmpeg -y -v error -i $v -f lavfi -i anullsrc=r=48000:cl=stereo -filter_complex "[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a pcm_s16le -ar 48000 -shortest $W/$s.mov 2>/dev/null || \
  ffmpeg -y -v error -i $v -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest $W/$s.mov
  echo "file '$W/$s.mov'" >> $W/list.txt
done
ffmpeg -y -v error -f concat -safe 0 -i $W/list.txt -c copy $W/joined.mov
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $W/joined.mov)
python3 -I /tmp/ace/pad.py $DUR $W/pad.wav
ffmpeg -y -v error -i $W/joined.mov -i $W/pad.wav -filter_complex \
 "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,asplit=2[v][sc];[1:a]volume=0.10[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0[a]" \
 -map 0:v -map "[a]" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration,size -of compact $OUT
