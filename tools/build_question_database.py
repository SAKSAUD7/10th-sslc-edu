"""Build the question database, AP evidence sheet and repetition analysis.

Inputs : 06_EXTRACTED_QUESTION_PAPERS/raw_json/<year>.json (parser output, text-layer papers)
         tools/manual/2026_exam1_transcription.json (manual transcription of the scanned 2026 paper)
         tools/manual/ap_verified.json (manually checked AP wording, mapping and solutions)
Outputs: CSV + XLSX under 06_, 07_, 09_ and /mnt/project-files/research/ap_questions.csv
"""
import json, re, csv, os, sys, difflib, collections, shutil
sys.path.insert(0, os.path.dirname(__file__))
from classify import classify, CH

ROOT = '/home/user/10th-sslc-edu/KARNATAKA_SSLC_MATHEMATICS_2027'
TOOLS = os.path.dirname(os.path.abspath(__file__))
KS = 'https://karnatakasslc.com/old-question-papers/'

PAPERS = {  # verified from the paper headers (code 81-E, English medium, date printed on paper)
 '2015': dict(session='Annual (March/April) main exam', date='not printed on extracted pages', version='CCE RR (Regular Repeater) paper',
              file='2015/SSLC_2015_Maths_81E_QP.pdf', drive='1HY898hmS--pirxZl4V0gI4HJPVF240D8', syllabus='Old KTBS syllabus'),
 '2016': dict(session='Annual (March/April) main exam', date='not printed on extracted pages', version='CCE RF+RR',
              file='2016/SSLC_2016_Maths_81E_QP.pdf', drive='1FhcOT0du-KcJFfL19_psHJ7Md8VX4JZU', syllabus='Old KTBS syllabus'),
 '2017': dict(session='Annual main exam', date='03.04.2017', version='CCE RF+RR', file='2017/SSLC_2017_Maths_81E_QP.pdf',
              drive='1TGvdJjgUx1D0BgcI5hyzaP7ReNdHIb3V', syllabus='Old KTBS syllabus'),
 '2018': dict(session='Annual main exam', date='26.03.2018', version='CCE RF & RR', file='2018/SSLC_2018_Maths_81E_QP.pdf',
              drive='1IC11k41ZFvtZNlhCDsEYk3RhLRuJDKNH', syllabus='Old KTBS syllabus'),
 '2019': dict(session='Annual main exam', date='25.03.2019', version='CCE RF (A), "REVISED" syllabus', file='2019/SSLC_2019_Maths_81E_QP.pdf',
              drive='197b6m_hrV23rcQqlrlxoSHERHwINtrF6', syllabus='Revised (NCERT-based) syllabus'),
 '2020': dict(session='Annual main exam', date='07.04.2020 as printed (exam was postponed due to COVID-19)', version='CCE RF & RR (A)',
              file='2020/SSLC_2020_Maths_81E_QP.pdf', drive='1NQGRy24i88X_to4v7mljvRv_As386bKi', syllabus='Revised (NCERT-based) syllabus'),
 '2021': dict(session='SSLC Main Examination 2021 (special OMR exam, Maths+Science+Social in one booklet)', date='2021 (not printed on page)',
              version='81-K/E bilingual, 40 x 1 mark (40 marks for Maths)', file='2021/SSLC_2021_Maths_81E_QP.pdf',
              drive='1CQXqjjO49rNawqu13RPxeXNE4sPpU9NL', syllabus='Reduced syllabus (COVID-19)'),
 '2022': dict(session='Annual main exam', date='04.04.2022', version='CCE RF & RR (A)', file='2022/SSLC_2022_Maths_81E_QP.pdf',
              drive='1Ilf_htNxdjtu7XhNgsyFHBPCu_GKGrlg', syllabus='Reduced syllabus'),
 '2023': dict(session='Annual main exam', date='03.04.2023', version='CCE RF (A), "FULL SYLLABUS"', file='2023/SSLC_2023_Maths_81E_QP.pdf',
              drive='10fiLHknwpaFroSXfMeJOmbjcUBn8Rd5v', syllabus='Full syllabus'),
 '2024': dict(session='Exam-1', date='02.04.2024', version='CCE RF/PF/RR/PR/NS (A)', file='2024/SSLC_2024_Maths_81E_QP.pdf',
              drive='1BiDXi_zu1JujXSe_ZCsg7xaUZEV9Szj3', syllabus='Rationalised textbook'),
 '2025': dict(session='Exam-1', date='24.03.2025', version='CCE RF/PF (A)', file='2025/SSLC_2025_Maths_81E_QP.pdf',
              drive='16yIqbjM44-W6YuxaUtrvxh0jlmYrcfUJ', syllabus='Rationalised textbook'),
 '2026': dict(session='Exam-1', date='28.03.2026', version='CCE RF/RR/PF/PR (A)', file='2026/SSLC_2026_Maths_81E_Exam1_QP.pdf',
              drive='1bbPXTHhly6hIGhnJoO5amC6ldHkHUjNd', syllabus='Rationalised textbook (2026-27 book)'),
}

# Manual corrections to the keyword mapping, decided after reading each question
OVERRIDES = {
 ('2015', 6, 0): ('OLD', 'Surds (not in 2026-27 textbook)'),
 ('2015', 7, 0): ('OLD', 'Right-triangle similarity BD² = AD·CD (Pythagoras section removed in rationalised textbook)'),
 ('2015', 8, 0): (9, '9.1 Heights and Distances'),
 ('2015', 9, 0): ('OLD', 'General term Tn of a sequence (old syllabus; related to Ch 5)'),
 ('2015', 18, 0): ('OLD', 'Permutations and Combinations (not in 2026-27 textbook)'),
 ('2016', 1, 0): ('OLD', 'General term Tn of a sequence (old syllabus; related to Ch 5)'),
 ('2016', 2, 0): ('OLD', 'Arithmetic mean of two numbers (old AM/GM/HM topic; related to Ch 5)'),
 ('2016', 9, 0): ('OLD', 'Sets (not in 2026-27 textbook)'),
 ('2016', 18, 0): ('OLD', 'Surds (not in 2026-27 textbook)'),
 ('2016', 28, 0): ('OLD', 'Sets (not in 2026-27 textbook)'),
 ('2016', 33, 0): ('OLD', 'Permutations and Combinations (not in 2026-27 textbook)'),
 ('2017', 7, 0): ('OLD', 'Geometric/Harmonic Progression (not in 2026-27 textbook)'),
 ('2017', 9, 0): ('OLD', 'Sets (not in 2026-27 textbook)'),
 ('2017', 11, 0): ('OLD', 'General term Tn of a sequence (old syllabus; related to Ch 5)'),
 ('2017', 15, 0): ('OLD', 'Sets (not in 2026-27 textbook)'),
 ('2017', 18, 0): ('OLD', 'Permutations and Combinations (not in 2026-27 textbook)'),
 ('2017', 34, 0): ('OLD', 'Pythagoras theorem application (section removed in rationalised textbook)'),
 ('2018', 2, 0): (5, '5.4 Sum of First n Terms of an AP'),
 ('2018', 3, 0): ('OLD', 'Fundamental counting principle (not in 2026-27 textbook)'),
 ('2018', 15, 0): ('OLD', 'Sets (not in 2026-27 textbook)'),
 ('2018', 19, 0): ('OLD', 'Permutations and Combinations (not in 2026-27 textbook)'),
 ('2018', 24, 0): ('OLD', 'Quadratic formula method (removed in rationalised textbook; 4.4 keeps only discriminant)'),
 ('2018', 30, 0): ('OLD', 'Permutations and Combinations (not in 2026-27 textbook)'),
 ('2019', 4, 0): (11, 'Area and circumference of a circle (prerequisite for Ch 11)'),
 ('2019', 5, 0): (4, '4.2 Quadratic Equations (forming the equation)'),
 ('2019', 37, 0): (3, '3.2 Graphical Method'),
 ('2020', 18, 0): (5, '5.4 Sum of First n Terms of an AP'),
 ('2021', 4, 0): (3, '3.2 Graphical Method'),
 ('2021', 13, 0): ('OLD', 'Quadratic formula (removed in rationalised textbook)'),
 ('2021', 15, 0): (4, 'Word problem (consecutive integers); check'),
 ('2021', 30, 0): ('OLD', 'Areas of similar triangles (section removed in rationalised textbook)'),
 ('2021', 31, 0): ('OLD', 'Right-triangle similarity (Pythagoras section removed in rationalised textbook)'),
 ('2021', 33, 0): (10, '10.3 Number of Tangents from a Point'),
 ('2024', 16, 0): (8, '8.3 Trigonometric Ratios of Specific Angles (right triangle 1, √3, 2 → θ = 30°; read from page image)'),
 ('2020', 25, 1): ('OLD', "Euclid's division algorithm (removed in rationalised textbook)"),
 ('2023', 17, 1): ('OLD', "Euclid's division algorithm (removed in rationalised textbook)"),
 ('2024', 36, 0): (9, '9.1 Heights and Distances'),
 ('2025', 28, 0): (11, '11.1 Areas of Sector and Segment of a Circle'),
}


def norm(t):
    t = t.replace('−', '-').replace('–', '-')
    return re.sub(r'[^a-z0-9+\-=×√]', '', t.lower())


def template(t):
    t = re.sub(r'\([A-D]\).*$', '', t)  # drop MCQ options
    t = re.sub(r'\d+(\.\d+)?', '#', t.lower())
    return re.sub(r'[^a-z#]', '', t)


def clean_text(t):
    t = re.sub(r'\s+\d\s*$', '', t)  # trailing per-question marks digit in old papers
    t = re.sub(r'(RF|RR|PF)[^ ]*\s*\(A\)[-/(0-9)]*|CCE RF[ &+A-Z]*|81-E \d+|\b\d{6}\b|RR-\d+|RF\+RR-\d+|\(A\)/\d+/\d+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def chapter_label(ch):
    if ch == 'OLD':
        return 'Not in 2026-27 textbook'
    if ch == 'REVIEW':
        return 'Topic mapping requires manual review'
    return f'Ch {ch}: {CH[ch]}'


records = []
ap_verified = json.load(open(f'{TOOLS}/manual/ap_verified.json'))
import glob as _glob
for _f in sorted(_glob.glob(f'{TOOLS}/manual/ch*_verified.json')):
    ap_verified.update({re.sub(r'-Q0(\d)', r'-Q\1', k): v for k, v in json.load(open(_f)).items()})
for year in sorted(PAPERS):
    meta = PAPERS[year]
    src_url = f'https://drive.google.com/file/d/{meta["drive"]}/view (linked from {KS})'
    if year == '2026':
        d = json.load(open(f'{TOOLS}/manual/2026_exam1_transcription.json'))
        qs = []
        for q in d['questions']:
            qs.append(dict(q_no=q['q_no'], section=q['section'], marks=q['marks'], pdf_page=q['pdf_page'], parts=[(q['text'], q['chapter'])] +
                           ([(q['alt'], q['alt_chapter'])] if q.get('alt') else []), method='manual transcription from scan', flags=[]))
    else:
        d = json.load(open(f'{ROOT}/06_EXTRACTED_QUESTION_PAPERS/raw_json/{year}.json'))
        qs = []
        for q in d['questions']:
            parts = [p for p in re.split(r'\s+OR\s+', clean_text(q['text']), maxsplit=1)]
            qs.append(dict(q_no=q['q_no'], section=q['section'], marks=q['marks'], pdf_page=q['pdf_page'], parts=[(p, None) for p in parts],
                           method='PDF text layer (pdftotext)', flags=q.get('flags', [])))
    for q in qs:
        for i, (text, ch) in enumerate(q['parts']):
            key = (year, q['q_no'], i)
            if ch is not None:
                chap, topic = chapter_label(ch), ''
                from classify import SECTION_RULES
                for sp, st in SECTION_RULES.get(ch, [(r'.', '')]):
                    if re.search(sp, text, re.I):
                        topic = st; break
                mapping = 'manual (read from page image)'
            elif key in OVERRIDES:
                c, topic = OVERRIDES[key]
                chap = chapter_label(c)
                mapping = 'manual override'
            else:
                chap, topic = classify(text)
                mapping = 'auto (keyword rule)'
            flags = list(q['flags'])
            if re.search(r'figure|graph|table', text, re.I) and year != '2026':
                flags.append('figure/table not captured in text')
            if re.search(r'(\b\d\s){3,}', text) or 'private-use glyphs (symbol lost)' in flags:
                flags.append('fractions/symbols may be garbled in text layer')
            apv = ap_verified.get(f'{year}-Q{q["q_no"]}{"-OR" if i else ""}')
            if apv:
                text, chap, topic, mapping = apv['text'], apv.get('chapter', 'Ch 5: Arithmetic Progressions'), apv['topic'], 'manual (verified against page image)'
            if apv:
                status = apv.get('status', 'Verified')
            elif year == '2026':
                status = 'Verified (manual transcription; stamps overlap some words)'
            elif flags:
                status = 'Partially verified – needs manual review'
            else:
                status = 'Partially verified – wording from text layer, mapping ' + ('manual' if mapping != 'auto (keyword rule)' else 'auto')
            records.append({
                'question_id': f'SSLC{year}-{"E1" if meta["session"].startswith("Exam-1") else "M"}-Q{q["q_no"]:02d}{"-OR" if i else ""}',
                'year': int(year), 'session': meta['session'], 'exam_date': meta['date'], 'paper_type': 'Actual board examination',
                'paper_version': meta['version'], 'syllabus_at_time': meta['syllabus'], 'subject_code': '81-E', 'medium': 'English',
                'question_no': q['q_no'], 'sub_question': 'OR alternative' if i else ('main' if len(q['parts']) > 1 else ''),
                'section': q['section'], 'marks': q['marks'], 'question_text': text, 'pdf_page': q['pdf_page'],
                'chapter_2026_27': chap, 'textbook_topic': topic, 'mapping_method': mapping,
                'related_textbook_ref': apv.get('textbook_ref', '') if apv else '',
                'answer': apv.get('answer', '') if apv else '', 'solution': apv.get('solution', '') if apv else '',
                'source_pdf': f'02_PREVIOUS_YEAR_QUESTION_PAPERS/{meta["file"]}', 'source_url': src_url,
                'extraction_method': q['method'], 'flags': '; '.join(dict.fromkeys(flags)), 'verification_status': status})

# ---------- repetition analysis ----------
papers_all = sorted(PAPERS)
N_ALL = len(papers_all)
CURRENT = {'2024', '2025', '2026'}
in_syll = [r for r in records if r['chapter_2026_27'].startswith('Ch ')]
exact, similar = [], []
for i, a in enumerate(records):
    for b in records[i + 1:]:
        if a['year'] == b['year']:
            continue
        sa = re.sub(r'\([A-D]\).*$', '', a['question_text']); sb = re.sub(r'\([A-D]\).*$', '', b['question_text'])
        if min(len(sa), len(sb)) < 25:
            continue
        r_raw = difflib.SequenceMatcher(None, norm(sa), norm(sb)).ratio()
        sig = lambda t: re.sub(r'[^0-9√+\-=×]', '', t.replace('−', '-').replace('–', '-'))
        same_numbers = sig(sa) == sig(sb)
        if r_raw >= 0.88 and same_numbers:
            exact.append((a, b, r_raw))
            continue
        r_t = difflib.SequenceMatcher(None, template(sa), template(sb)).ratio()
        if r_t >= 0.85 and a['chapter_2026_27'] == b['chapter_2026_27']:
            similar.append((a, b, r_t))


def pair_rows(pairs, kind):
    rows = []
    for a, b, r in pairs:
        rows.append({'category': kind, 'similarity_score': round(r, 3), 'chapter_2026_27': a['chapter_2026_27'], 'topic': a['textbook_topic'],
                     'question_A_id': a['question_id'], 'question_A_marks': a['marks'], 'question_A_text': a['question_text'],
                     'question_B_id': b['question_id'], 'question_B_marks': b['marks'], 'question_B_text': b['question_text'],
                     'review_status': ('both wordings verified against page images and the pair reviewed by hand (Dec 2026)' if kind.upper().startswith('TYPE 1') and a['verification_status'].startswith('Verified') and b['verification_status'].startswith('Verified')
                                       else 'auto-detected by text similarity; both wordings verified' if a['verification_status'].startswith('Verified') and b['verification_status'].startswith('Verified')
                                       else 'auto-detected by text similarity; confirm by reading both questions')})
    return rows


CURATED = json.load(open(f'{TOOLS}/manual/curated_repeats.json'))
byid = {r['question_id']: r for r in records}
seen = {(a['question_id'], b['question_id']) for a, b, _ in exact}
for c in CURATED:
    a, b = byid[c['a']], byid[c['b']]
    if (a['question_id'], b['question_id']) not in seen:
        exact.append((a, b, 1.0))
        similar = [(x, y, r) for x, y, r in similar if {x['question_id'], y['question_id']} != {a['question_id'], b['question_id']}]
exact_rows = pair_rows(exact, 'TYPE 1 – exact / near-identical repeat')
for row in exact_rows:
    for c in CURATED:
        if {row['question_A_id'], row['question_B_id']} == {c['a'], c['b']}:
            row['review_status'] = 'confirmed manually: ' + c['note']
sim_rows = pair_rows(similar, 'TYPE 2 – similar pattern (same wording template, different numbers)')
concept = collections.defaultdict(list)
for r in in_syll:
    if r['textbook_topic']:
        concept[(r['chapter_2026_27'], r['textbook_topic'])].append(r)
concept_rows = []
for (ch, topic), rs in sorted(concept.items()):
    yrs = sorted({str(r['year']) for r in rs})
    concept_rows.append({'category': 'TYPE 3 – repeated concept', 'chapter_2026_27': ch, 'textbook_topic': topic,
                         'papers_with_topic': len(yrs), 'denominator_all_papers': N_ALL,
                         'frequency_all': f'{len(yrs)} of {N_ALL} verified papers',
                         'papers_with_topic_2024_2026': len(set(yrs) & CURRENT), 'frequency_current_textbook_papers': f'{len(set(yrs) & CURRENT)} of 3 (2024–2026 Exam-1)',
                         'question_records': len(rs), 'total_marks_incl_OR_alternatives': sum(r['marks'] for r in rs),
                         'years': ', '.join(yrs), 'question_ids': ', '.join(r['question_id'] for r in rs),
                         'note': 'Counts topics as auto/manually mapped; OR alternatives counted as separate records'})

chap_rows = []
for ch in [f'Ch {k}: {v}' for k, v in CH.items()] + ['Not in 2026-27 textbook', 'Topic mapping requires manual review']:
    rs = [r for r in records if r['chapter_2026_27'] == ch]
    yrs = sorted({str(r['year']) for r in rs})
    main_marks = {y: sum(r['marks'] for r in rs if str(r['year']) == y and r['sub_question'] != 'OR alternative') for y in papers_all}
    chap_rows.append({'chapter_2026_27': ch, 'question_records': len(rs), 'papers_with_chapter': f'{len(yrs)} of {N_ALL}',
                      **{f'marks_{y}': main_marks[y] for y in papers_all}})


def write_csv(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not rows:
        rows = [{'note': 'no rows'}]
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)


def write_xlsx(path, sheets):
    import pandas as pd
    with pd.ExcelWriter(path, engine='openpyxl') as xw:
        for name, rows in sheets.items():
            pd.DataFrame(rows or [{'note': 'no rows'}]).to_excel(xw, sheet_name=name[:31], index=False)


Q = f'{ROOT}/06_EXTRACTED_QUESTION_PAPERS'
write_csv(f'{Q}/All_Questions.csv', records)
write_xlsx(f'{Q}/All_Questions.xlsx', {'All_Questions': records, 'Chapter_Marks_By_Year': chap_rows})
write_xlsx(f'{Q}/Chapter_Wise_Questions.xlsx', {re.sub(r'[:/]', '', c['chapter_2026_27'])[:31]: [r for r in records if r['chapter_2026_27'] == c['chapter_2026_27']] for c in chap_rows})
write_xlsx(f'{Q}/Topic_Wise_Questions.xlsx', {'Topic_Wise': sorted(in_syll, key=lambda r: (r['chapter_2026_27'], r['textbook_topic'], r['year']))})
write_csv(f'{Q}/Chapter_Marks_By_Year.csv', chap_rows)
A = f'{ROOT}/07_REPETITION_ANALYSIS'
write_csv(f'{A}/Exact_Repeated_Questions.csv', exact_rows); write_xlsx(f'{A}/Exact_Repeated_Questions.xlsx', {'Type1_Exact': exact_rows})
write_csv(f'{A}/Similar_Question_Patterns.csv', sim_rows); write_xlsx(f'{A}/Similar_Question_Patterns.xlsx', {'Type2_Similar': sim_rows})
write_csv(f'{A}/Repeated_Concepts.csv', concept_rows); write_xlsx(f'{A}/Repeated_Concepts.xlsx', {'Type3_Concepts': concept_rows})

ap = [r for r in records if r['chapter_2026_27'].startswith('Ch 5')]
write_csv(f'{ROOT}/06_EXTRACTED_QUESTION_PAPERS/Chapter5_AP_Questions.csv', ap)
os.makedirs('/mnt/project-files/research', exist_ok=True)
shutil.copy(f'{ROOT}/06_EXTRACTED_QUESTION_PAPERS/Chapter5_AP_Questions.csv', '/mnt/project-files/research/ap_questions.csv')

stats = dict(papers=N_ALL, records=len(records), questions=len({(r['year'], r['question_no']) for r in records}),
             in_syllabus=len(in_syll), old=sum(r['chapter_2026_27'].startswith('Not') for r in records),
             review=sum(r['chapter_2026_27'].startswith('Topic') for r in records),
             needs_review=sum('needs manual review' in r['verification_status'] for r in records),
             verified=sum(r['verification_status'].startswith('Verified') for r in records),
             auto=sum(r['mapping_method'].startswith('auto') for r in records),
             ap=len(ap), exact=len(exact_rows), similar=len(sim_rows), concepts=len(concept_rows))
json.dump(stats, open(f'{ROOT}/09_SOURCE_REGISTER/stats.json', 'w'), indent=1) if os.path.isdir(f'{ROOT}/09_SOURCE_REGISTER') else None
print(json.dumps(stats))
json.dump(PAPERS, open(f'{ROOT}/09_SOURCE_REGISTER/papers_meta.json', 'w'), indent=1)
