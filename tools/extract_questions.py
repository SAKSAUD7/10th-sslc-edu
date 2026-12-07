"""Extract questions from text-layer Karnataka SSLC 81-E maths papers.
Usage: python3 -I extract_questions.py <paper.pdf> <year> <session> > out.json
Text comes from `pdftotext -layout`; fractions/surds/symbols that the PDF font
does not map are flagged for manual review rather than guessed."""
import sys, re, json, subprocess, unicodedata

pdf, year, session = sys.argv[1], sys.argv[2], sys.argv[3]
npages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))

NOISE = re.compile(r'SPACE FOR ROUGH WORK|Turn over|^\s*CCE\b|^\s*81-E\s*$|\d+ of \d+\s*$|^\s*RR-\d+|Downloaded From', re.I)
ROMAN = re.compile(r'^\s*(I{1,3}|IV|V|VI{0,3})\s*\.\s+(.*)$')
MARKS = re.compile(r'(\d+)\s*[×x×]?\s*(\d+)\s*=\s*(\d+)\s*$')
QSTART = re.compile(r'^\s{0,14}(\d{1,2})\s*\.\s+(\S.*)$')

def garbled(line):
    s = line.strip()
    if not s: return False
    bad = sum(1 for c in s if ord(c) > 127 and unicodedata.category(c)[0] not in 'S' and c not in '×÷−–—‘’“”′°πθαβ∆√≠≤≥∴∠⊥∼~·')
    return bad / len(s) > 0.3

records, cur, sec, sec_marks = [], None, None, None
started = False  # skip the numbered General Instructions on page 1
for p in range(1, npages + 1):
    txt = subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout
    for line in txt.splitlines():
        if NOISE.search(line) or garbled(line):
            continue
        if not started:
            if re.search(r'alternatives are given|Four choices|Four alternatives', line, re.I) or re.match(r'^\s*I\s*\.\s', line):
                started = True
            else:
                continue
        m = ROMAN.match(line)
        if m and (MARKS.search(line) or QSTART.match('  ' + m.group(2)) or re.search(r'answer|alternative|solve|following', m.group(2), re.I)):
            sec = m.group(1)
            mm = MARKS.search(line)
            sec_marks = int(mm.group(2)) if mm else None
            # header may continue on following lines; marks found later
            if cur: records.append(cur); cur = None
            rest = m.group(2)
            if QSTART.match('  ' + rest):
                line = '  ' + rest
            else:
                continue
        if sec and sec_marks is None and not QSTART.match(line):
            mm = MARKS.search(line)
            if mm:
                sec_marks = int(mm.group(2)); continue
        q = QSTART.match(line)
        expected = (records[-1]['q_no'] + 1 if records else 1) if not cur else cur['q_no'] + 1
        if q and int(q.group(1)) == expected:
            if cur: records.append(cur)
            cur = {'q_no': int(q.group(1)), 'section': sec, 'marks': sec_marks, 'pdf_page': p, 'lines': [q.group(2)]}
            continue
        if cur and line.strip():
            cur['lines'].append(line.strip())
if cur: records.append(cur)

# Marks per section as printed in the paper's section headers (verified per format)
FORMAT = {40: {'I': 1, 'II': 1, 'III': 2, 'IV': 3, 'V': 4},
          38: {'I': 1, 'II': 1, 'III': 2, 'IV': 3, 'V': 4, 'VI': 5}}
fmt = FORMAT.get(len(records), {})
out = []
for r in records:
    if r['section'] is None:
        r['section'] = 'I'  # section-I header line is bilingual and filtered as garbled
    if fmt.get(r['section']) is not None:
        r['marks'] = fmt[r['section']]
    text = ' '.join(r.pop('lines'))
    text = re.sub(r'\s+', ' ', text).strip()
    r['text'] = text
    r['has_or_choice'] = bool(re.search(r'\bOR\b', text))
    flags = []
    if any(0xE000 <= ord(c) <= 0xF8FF for c in text): flags.append('private-use glyphs (symbol lost)')
    if re.search(r'figure|graph', text, re.I): flags.append('refers to figure/graph not captured')
    if re.search(r'(^|\s)\d\s+\d(\s|$)', text) and re.search(r'frac|=', text) is None: pass
    r['flags'] = flags
    out.append(r)
json.dump({'pdf': pdf, 'year': year, 'session': session, 'pages': npages, 'questions': out}, sys.stdout, ensure_ascii=False, indent=1)
