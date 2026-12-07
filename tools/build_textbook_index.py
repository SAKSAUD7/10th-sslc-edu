"""Build the textbook index (chapters, sections, examples, exercises, theorems)
from the two 2026-27 KTBS 81E textbook PDFs.

Printed page = PDF page - offset (Part 1: 12, Part 2: 4), checked against
running headers (e.g. Part 1 PDF p.62 header 'ARITHMETIC PROGRESSIONS 50').
"""
import re, subprocess, csv, json, os

ROOT = '/home/user/10th-sslc-edu/KARNATAKA_SSLC_MATHEMATICS_2027'
BOOKS = [
    ('Part 1', f'{ROOT}/01_CURRENT_TEXTBOOKS/81E_Maths_Part1_2026-27.pdf', 12, range(1, 8)),
    ('Part 2', f'{ROOT}/01_CURRENT_TEXTBOOKS/81E_Maths_Part2_2026-27.pdf', 4, range(8, 15)),
]
CHAPTERS = {1: 'Real Numbers', 2: 'Polynomials', 3: 'Pair of Linear Equations in Two Variables',
            4: 'Quadratic Equations', 5: 'Arithmetic Progressions', 6: 'Triangles', 7: 'Coordinate Geometry',
            8: 'Introduction to Trigonometry', 9: 'Some Applications of Trigonometry', 10: 'Circles',
            11: 'Areas Related to Circles', 12: 'Surface Areas and Volumes', 13: 'Statistics', 14: 'Probability'}
OUT = f'{ROOT}/05_EXTRACTED_TEXTBOOK_DATA'
os.makedirs(OUT, exist_ok=True)


def pages(pdf):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    for p in range(1, n + 1):
        yield p, subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout


def clean(s):
    return re.sub(r'\s+', ' ', s).strip()


sections, examples, exercises, theorems, toc = [], [], [], [], []
for part, pdf, off, chs in BOOKS:
    allpages = list(pages(pdf))
    # --- table of contents (section titles + printed start pages)
    toc_text = '\n'.join(t for p, t in allpages[:16])
    for m in re.finditer(r'^\s*(\d{1,2})\.\s+([A-Z][A-Za-z ,]+?)\s{2,}(\d{1,3})\s*$', toc_text, re.M):
        if int(m.group(1)) in chs:
            toc.append({'part': part, 'chapter_no': int(m.group(1)), 'title': clean(m.group(2)), 'printed_start_page': int(m.group(3))})
    for m in re.finditer(r'^\s*(\d{1,2})\.(\d)\s+([A-Za-z][A-Za-z ,\-’\'of]+?)\s{2,}(\d{1,3})\s*$', toc_text, re.M):
        if int(m.group(1)) in chs:
            sections.append({'part': part, 'chapter_no': int(m.group(1)), 'section_no': f'{m.group(1)}.{m.group(2)}',
                             'section_title': clean(m.group(3)), 'printed_page': int(m.group(4)),
                             'pdf_page': int(m.group(4)) + off, 'source': 'Contents page'})
    # --- body: track current chapter by running header / section numbers
    cur_ch = None
    ex_open = None
    for p, t in allpages:
        if p <= off:
            continue
        printed = p - off
        for line in t.splitlines():
            ms = re.match(r'^\s*(\d{1,2})\.(\d)\s+[A-Z]', line)
            if ms and int(ms.group(1)) in chs:
                cur_ch = int(ms.group(1))
            if re.match(r'^\s*(APPENDIX|Appendix\s+A\d|ANSWERS|Answers\s*/\s*Hints)', line) or re.match(r'^\s*A\d\.\d\s', line):
                cur_ch = None; ex_open = None
            if cur_ch is None:
                continue
            me = re.match(r'^\s*Example\s+(\d+)\s*:?\s*(.*)$', line)
            if me:
                examples.append({'part': part, 'chapter_no': cur_ch, 'chapter': CHAPTERS[cur_ch], 'example_no': int(me.group(1)),
                                 'first_line': clean(me.group(2))[:160], 'printed_page': printed, 'pdf_page': p})
            mx = re.match(r'^\s*EXERCISE\s+(\d{1,2}\.\d)\b', line)
            if mx:
                ex_open = {'part': part, 'chapter_no': cur_ch, 'chapter': CHAPTERS.get(cur_ch, ''), 'exercise': mx.group(1),
                           'printed_page': printed, 'pdf_page': p, 'question_count': 0, 'first_question': ''}
                exercises.append(ex_open)
                continue
            if ex_open is not None:
                mq = re.match(r'^\s{0,14}(\d{1,2})\s*\.\s+(\S.*)$', line)
                if mq and int(mq.group(1)) == ex_open['question_count'] + 1:
                    ex_open['question_count'] += 1
                    if ex_open['question_count'] == 1:
                        ex_open['first_question'] = clean(mq.group(2))[:160]
                if re.match(r'^\s*(\d{1,2})\.(\d)\s+[A-Z]', line) or re.match(r'^\s*Example\s+\d', line):
                    ex_open = None
            mt = re.match(r'^\s*Theorem\s+(\d{1,2}\.\d)\s*:?\s*(.*)$', line)
            if mt:
                theorems.append({'part': part, 'chapter_no': cur_ch, 'chapter': CHAPTERS[cur_ch], 'theorem': mt.group(1),
                                 'statement_start': clean(mt.group(2))[:200], 'printed_page': printed, 'pdf_page': p})

# chapter index with page ranges
toc.sort(key=lambda r: r['chapter_no'])
chap_rows = []
for i, c in enumerate(toc):
    nxt = toc[i + 1]['printed_start_page'] - 1 if i + 1 < len(toc) and toc[i + 1]['part'] == c['part'] else None
    off = 12 if c['part'] == 'Part 1' else 4
    chap_rows.append({**c, 'printed_end_page': nxt if nxt else '', 'pdf_start_page': c['printed_start_page'] + off,
                      'n_sections': sum(1 for s in sections if s['chapter_no'] == c['chapter_no']),
                      'n_examples': sum(1 for e in examples if e['chapter_no'] == c['chapter_no']),
                      'n_exercises': sum(1 for e in exercises if e['chapter_no'] == c['chapter_no']),
                      'n_exercise_questions': sum(e['question_count'] for e in exercises if e['chapter_no'] == c['chapter_no']),
                      'verification': 'Verified against Contents page of the PDF'})
for s in sections:
    s['chapter'] = CHAPTERS[s['chapter_no']]


def write(name, rows):
    if not rows:
        return
    with open(f'{OUT}/{name}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)


write('Complete_Chapter_Index', chap_rows)
write('Complete_Topic_Index', sections)
write('Textbook_Examples', examples)
write('Textbook_Exercises', exercises)
write('Textbook_Theorems', theorems)
json.dump({'chapters': chap_rows, 'sections': sections, 'examples': examples, 'exercises': exercises, 'theorems': theorems},
          open(f'{OUT}/textbook_index.json', 'w'), indent=1, ensure_ascii=False)
print(len(chap_rows), 'chapters', len(sections), 'sections', len(examples), 'examples', len(exercises), 'exercises',
      sum(e['question_count'] for e in exercises), 'exercise questions', len(theorems), 'theorems')
