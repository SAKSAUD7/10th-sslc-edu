# usage: publish.sh WORKDIR NAME SHORT(e.g. Ch01_03) SCRIPT [CHAPTER_FOLDER]  (source sheet must already exist at WORKDIR/sheet.md)
set -e
D=$1; N=$2; S=$3; SC=$4; CH=${5:-ch01-real-numbers}
V=/home/user/10th-sslc-edu/videos/$CH/$N; mkdir -p $V/source
cp $D/final/$N.mp4 $V/${N}_1080p.mp4; cp $D/cs/contact.png $V/${S}_contact_sheet.png
cp $D/narration.json $V/${S}_narration.json; cp $D/timing.json $V/${S}_scene_timings.json; cp $D/sheet.md $V/${S}_source_sheet.md
cp /tmp/ace/{ace_style.py,$SC,narr.py,pad.py,assemble.sh,render_hq.sh,render_lq.sh,sheet.py,publish.sh} $V/source/; cp $D/narration.json $V/source/
cp $D/final/$N.mp4 /mnt/project-files/videos/$N.mp4
mkdir -p /mnt/project-files/videos/$CH/$N; cp -r $V/. /mnt/project-files/videos/$CH/$N/
[ -f /home/user/10th-sslc-edu/videos/$CH/README.md ] && cp /home/user/10th-sslc-edu/videos/$CH/README.md /mnt/project-files/videos/$CH/ || true
cd /home/user/10th-sslc-edu && git add videos && git commit -q -m "Add $S video: $N (ACE)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01935jeJNvP9dbPtUbRDAYHq" && git push -q origin claude/project-thread-lwb92z && git log --oneline -1
