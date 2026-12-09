"""Write packages/catalog/data/transcripts.json: the narration of every video that has
no narration.json, read from its Manim source with narrate.py.

Usage: python3 packages/catalog/transcripts/build_all.py [videos-root ...]   (default: videos)
Needs numpy. Entries already in the file are kept unless the video is found again.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'data', 'transcripts.json')
roots = sys.argv[1:] or ['videos']
data = json.load(open(OUT)) if os.path.exists(OUT) else {}
for root in roots:
    for ch in sorted(os.listdir(root)):
        if not re.match(r'ch\d\d-', ch):
            continue
        for v in sorted(os.listdir(os.path.join(root, ch))):
            d = os.path.join(root, ch, v)
            m = re.match(r'(Ch\d\d_\d\d)_', v)
            if not m or not os.path.isdir(os.path.join(d, 'source')):
                continue
            vid = m.group(1)
            if any(os.path.exists(os.path.join(d, p)) for p in (f'{vid}_narration.json', 'source/narration.json')):
                continue
            with tempfile.NamedTemporaryFile(suffix='.json') as t:
                r = subprocess.run([sys.executable, os.path.join(HERE, 'narrate.py'), os.path.abspath(os.path.join(d, 'source')), t.name],
                                   capture_output=True, text=True, timeout=120)
                try:
                    res = json.load(open(t.name))
                except Exception:
                    print(vid, 'failed:', (r.stderr or r.stdout).strip().splitlines()[-1:])
                    continue
            if res['errors']:
                print(vid, 'partial, skipped:', res['errors'][:2])
                continue
            data[vid] = [l for l in res['lines'] if l.strip()]
            print(vid, len(data[vid]), 'lines')
json.dump(dict(sorted(data.items())), open(OUT, 'w'), indent=1, ensure_ascii=False)
