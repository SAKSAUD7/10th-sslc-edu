# usage: render_hq.sh WORKDIR SCRIPT N
D=$1; S=$2; N=$3
export ACE_DIR=$D
cd /tmp/ace
seq 1 $N | xargs -P 4 -I{} sh -c "manim -r 1920,1080 --frame_rate 30 --media_dir $D/hq/S{} -o S{} $S S{} > $D/hq_S{}.log 2>&1 && echo S{} done || echo S{} FAIL"
