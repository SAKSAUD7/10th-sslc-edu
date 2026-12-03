"""2021 SSLC was a special bilingual OMR paper (Maths Q1-40, 1 mark each).
Each question is printed in Kannada then English; we keep only the English stem
and the English option lines (the last option block in each question)."""
import sys, re, json, subprocess, unicodedata
pdf = sys.argv[1]
def garbled(s):
    s = s.strip()
    if not s: return True
    bad = sum(1 for c in s if ord(c) > 127 and c not in '×÷−–—‘’“”′°πθαβ∆√≠≤≥∴∠⊥∼~·')
    return bad / len(s) > 0.2
qs, cur = [], None
for p in range(5, 33):
    t = subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout
    for line in t.splitlines():
        if re.search(r'of\s+32|81-K/E|1111|Subject : SCIENCE', line): 
            if 'SCIENCE' in line: break
            continue
        m = re.match(r'^(\d{1,2})\.\s+(.*)$', line)
        if m and int(m.group(1)) == (cur['q_no'] + 1 if cur else 1):
            if cur: qs.append(cur)
            if int(m.group(1)) > 40: cur = None; break
            cur = {'q_no': int(m.group(1)), 'pdf_page': p, 'lines': []}
            if not garbled(m.group(2)): cur['lines'].append(m.group(2).strip())
            continue
        if cur is not None: cur['lines'].append(line.rstrip())
    if cur is None and qs: break
if cur: qs.append(cur)
out = []
for q in qs[:40]:
    L = [l for l in q.pop('lines') if l.strip()]
    opt_idx = [i for i, l in enumerate(L) if re.match(r'\s*\((A|B|C|D)\)', l)]
    # English stem: lines between the first option block and the last option block that are not garbled
    stem, opts = [], []
    blocks, b = [], []
    for i, l in enumerate(L):
        if i in opt_idx: b.append(l.strip())
        else:
            if b: blocks.append(b); b = []
            if not garbled(l): stem.append(l.strip())
    if b: blocks.append(b)
    eng = [o for o in (blocks[-1] if blocks else []) if not garbled(o)]
    text = re.sub(r'\s+', ' ', ' '.join(stem + eng)).strip()
    flags = ['bilingual paper: English stem reconstructed from layout']
    if any(garbled(o) for o in (blocks[-1] if blocks else [])): flags.append('options partly in Kannada glyphs')
    out.append({**q, 'section': 'I', 'marks': 1, 'text': text, 'has_or_choice': False, 'flags': flags})
json.dump({'pdf': pdf, 'year': '2021', 'session': 'Main (special OMR exam)', 'questions': out}, sys.stdout, ensure_ascii=False, indent=1)
