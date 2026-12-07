# usage: render_video.sh <dir> <pyfile> <parts...>
D=$1; F=$2; shift 2
cd $D
for s in "$@"; do
  timeout 3000 manim -r 1920,1080 --frame_rate 30 --disable_caching --media_dir $D/hq/${MB:-main} -o $s $F $s > $D/hq_$s.log 2>&1 && echo "$s ok" || echo "$s FAIL"
done
