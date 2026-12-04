# usage: render_lq.sh WORKDIR SCRIPT N  -> renders 480p and builds contact sheets
D=$1; S=$2; N=$3
export ACE_DIR=$D
cd /tmp/ace
seq 1 $N | xargs -P 4 -I{} sh -c "manim -ql --media_dir $D/lq/S{} -o S{} $S S{} > $D/lq_S{}.log 2>&1 && echo S{} ok || (echo S{} FAIL; tail -4 $D/lq_S{}.log)"
mkdir -p $D/fr
for i in $(seq 1 $N); do v=$(find $D/lq/S$i -name "S$i.mp4"|head -1); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $v); for f in 0.45 0.93; do t=$(python3 -c "print($d*$f)"); ffmpeg -v error -y -ss $t -i $v -frames:v 1 $D/fr/S${i}_$f.png; done; done
python3 /tmp/ace/sheet.py $D
