# AP-01 · What Is an Arithmetic Progression?

First 360Devraise pilot video (Karnataka SSLC Class 10 Mathematics, Arithmetic Progressions). Runtime is 2:57, at 1080p.

- `AP01_What_is_an_AP_1080p.mp4`: the final video
- `AP01_research_and_storyboard.md`: research sheet, the 8-scene storyboard with exact narration, and the source block (each source marked verified, partially verified or unverified)
- `AP01_narration.json`, `AP01_scene_timings.json`: narration script and per-line timings
- `source/`: how to re-render the video. `narr.py` makes the voiceover (Kokoro TTS), `ap_video.py` holds the Manim scenes S1–S8, `pad.py` makes the background music, and `assemble.sh` builds the final mp4.

To re-render:
```
python3 narr.py
for s in S1 S2 S3 S4 S5 S6 S7 S8; do manim -r 1920,1080 --frame_rate 30 --media_dir hq -o $s ap_video.py $s; done
bash assemble.sh
```
(Paths in the scripts point to /tmp/ap. Change them to match your machine.)
