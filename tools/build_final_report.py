"""Final research report (Markdown) + rule-based topic priority table."""
import csv, json, collections
import pandas as pd
ROOT = '/home/user/10th-sslc-edu/KARNATAKA_SSLC_MATHEMATICS_2027'
Q = list(csv.DictReader(open(f'{ROOT}/06_EXTRACTED_QUESTION_PAPERS/All_Questions.csv', encoding='utf-8')))
CON = list(csv.DictReader(open(f'{ROOT}/07_REPETITION_ANALYSIS/Repeated_Concepts.csv', encoding='utf-8')))
EX = list(csv.DictReader(open(f'{ROOT}/07_REPETITION_ANALYSIS/Exact_Repeated_Questions.csv', encoding='utf-8')))
SIM = list(csv.DictReader(open(f'{ROOT}/07_REPETITION_ANALYSIS/Similar_Question_Patterns.csv', encoding='utf-8')))
TB = json.load(open(f'{ROOT}/05_EXTRACTED_TEXTBOOK_DATA/textbook_index.json'))
RS = json.load(open(f'{ROOT}/09_SOURCE_REGISTER/report_stats.json'))
MISS = list(csv.DictReader(open(f'{ROOT}/09_SOURCE_REGISTER/Missing_Documents.csv')))
BP = list(csv.DictReader(open(f'{ROOT}/04_BLUEPRINT/Blueprint_2026_27_extracted.csv')))

pri = []
for c in CON:
    n_all, n_cur = int(c['papers_with_topic']), int(c['papers_with_topic_2024_2026'])
    if n_cur >= 2 or n_all >= 6:
        p, why = 'HIGH', f"in {n_cur} of 3 current-textbook papers and {n_all} of 12 papers overall"
    elif n_all >= 2:
        p, why = 'MEDIUM', f"in {n_all} of 12 papers ({n_cur} of 3 recent)"
    else:
        p, why = 'FOUNDATIONAL', f"in {n_all} of 12 papers; keep because the textbook section is needed for other questions"
    pri.append({'chapter': c['chapter_2026_27'], 'topic': c['textbook_topic'], 'priority': p, 'evidence': why,
                'years': c['years'], 'note': 'Rule-based from mapped questions; review before final video plan. Not a prediction.'})
pd.DataFrame(pri).to_csv(f'{ROOT}/10_FINAL_RESEARCH/Topic_Priority_Evidence.csv', index=False)
pd.DataFrame(pri).to_excel(f'{ROOT}/10_FINAL_RESEARCH/Topic_Priority_Evidence.xlsx', index=False)

L = ['# Karnataka SSLC Mathematics (81-E) research database – completion report', '',
     'Prepared for 360Devraise. Target: SSLC 2027, English medium, 2026–27 textbook. Every count below comes from files in this folder.', '',
     '## 1. Key finding about the textbook', '',
     'The 2026–27 KTBS 81E textbook is the rationalised NCERT-based edition. **Arithmetic Progressions is Chapter 5 (Part 1, printed pp.48–71), not Chapter 1.** '
     'Chapter order: 1 Real Numbers, 2 Polynomials, 3 Pair of Linear Equations, 4 Quadratic Equations, 5 Arithmetic Progressions, 6 Triangles, 7 Coordinate Geometry (Part 1); '
     '8 Introduction to Trigonometry, 9 Some Applications of Trigonometry, 10 Circles, 11 Areas Related to Circles, 12 Surface Areas and Volumes, 13 Statistics, 14 Probability (Part 2). '
     'The 2026–27 KSEAB blueprint lists the same chapters.', '',
     '## 2. Completion summary', '', '| Item | Count |', '|---|---|',
     '| Textbook PDFs collected | 2 (Part 1: 152 PDF pages, Part 2: 128 PDF pages) |',
     f"| Actual board papers collected | 12 (one per year 2015–2026; 2024–2026 are Exam-1) |",
     '| Official answer keys | 1 (2026 Exam-1) |',
     '| Question-bank documents | 1 (LBA bank, 405 pages; not yet extracted) |',
     '| Blueprint documents | 1 (2026–27, extracted) |',
     '| Model papers (kept separate) | 4 papers + 4 model answers (2026–27) |',
     f"| Questions extracted | {len({(r['year'], r['question_no']) for r in Q})} questions, {len(Q)} records incl. OR alternatives |",
     f"| Textbook chapters indexed | {len(TB['chapters'])} |",
     f"| Sections / examples / exercises / theorems indexed | {len(TB['sections'])} / {len(TB['examples'])} / {len(TB['exercises'])} / {len(TB['theorems'])} |",
     f"| Records mapped to a 2026–27 chapter | {sum(r['chapter_2026_27'].startswith('Ch ') for r in Q)} |",
     f"| Records outside the 2026–27 textbook (old syllabus) | {sum(r['chapter_2026_27'].startswith('Not') for r in Q)} |",
     f"| Records whose mapping needs manual review | {sum(r['chapter_2026_27'].startswith('Topic') for r in Q)} |",
     f"| Records verified against page images | {sum(r['verification_status'].startswith('Verified') for r in Q)} (all of Ch 1, all of Ch 5, all of 2026) |",
     f"| Records needing manual review (symbols/figures) | {sum('needs manual review' in r['verification_status'] for r in Q)} |",
     f"| Type 1 exact-repeat pairs / Type 2 similar pairs / Type 3 concept rows | {len(EX)} / {len(SIM)} / {len(CON)} |",
     f"| Missing documents | {len(MISS)} (see 09_SOURCE_REGISTER/Missing_Documents.csv) |", '',
     '**Not 100% complete.** Exam-2/Exam-3 sessions for 2024–2026, supplementary papers 2015–2023 and most official keys are missing because the official KSEAB site refuses connections from this cloud machine.', '',
     '## 3. Year-wise coverage', '', '| Year | Collected | Missing |', '|---|---|---|']
for b in RS['by_paper']:
    miss = {'2024': 'Exam-2, Exam-3', '2025': 'Exam-2, Exam-3', '2026': 'Exam-2'}.get(str(b['year']), 'Supplementary')
    L.append(f"| {b['year']} | {b['session']} ({b['questions']} questions, {b['marks_total_main']} marks) | {miss} |")
L += ['', '## 4. 2026–27 blueprint (verified)', '', '| Chapter | 1M | 2M | 3M | 4M | 5M | Marks |', '|---|---|---|---|---|---|---|']
L += [f"| Ch {b['textbook_chapter_no']} {b['chapter']} | {b['1_mark_qns']} | {b['2_mark_qns']} | {b['3_mark_qns']} | {b['4_mark_qns']} | {b['5_mark_qns']} | {b['total_marks']} |" for b in sorted(BP, key=lambda b: int(b['textbook_chapter_no']))]
L += ['', 'Internal choice: 2 two-mark, 4 three-mark, 2 four-mark and 1 five-mark question have an OR alternative.', '',
      '## 5. Chapter marks in each paper (main questions, OR alternatives excluded)', '']
cm = list(csv.DictReader(open(f'{ROOT}/06_EXTRACTED_QUESTION_PAPERS/Chapter_Marks_By_Year.csv')))
yrs = [k for k in cm[0] if k.startswith('marks_')]
L += ['| Chapter | ' + ' | '.join(y[6:] for y in yrs) + ' |', '|---|' + '---|' * len(yrs)]
L += [f"| {c['chapter_2026_27']} | " + ' | '.join(c[y] for y in yrs) + ' |' for c in cm]
L += ['', 'Check: the 2026 column (fully hand-verified) matches the 2026–27 blueprint marks for every chapter. Since 4 December 2026 every question mapped to a 2026–27 chapter has also been checked against its page image, so the other columns are verified too; differences from the blueprint in older years reflect older blueprints.', '',
      '## 6. Topic priority (evidence-based, not a prediction)', '', '| Chapter | Topic | Priority | Evidence |', '|---|---|---|---|']
L += [f"| {p['chapter']} | {p['topic']} | {p['priority']} | {p['evidence']} |" for p in sorted(pri, key=lambda p: (p['chapter'], p['priority']))]
L += ['', '## 7. Files', '', '- `05_EXTRACTED_TEXTBOOK_DATA/` chapter, topic, example, exercise and theorem indexes (CSV + XLSX)',
      '- `06_EXTRACTED_QUESTION_PAPERS/All_Questions.csv|xlsx` every question with year, session, Q no., marks, PDF page, chapter, topic, source link and status',
      '- `07_REPETITION_ANALYSIS/` Type 1 exact, Type 2 similar, Type 3 concept files', '- `09_SOURCE_REGISTER/` source links, missing documents and verification report',
      '- `10_FINAL_RESEARCH/chapter_evidence/` one evidence sheet per chapter', '- `tools/` the scripts that rebuild everything', '',
      '## 8. Method and limits', '',
      '- Text-layer papers (2015–2025) were parsed with pdftotext. Fractions, roots and figures can be garbled; those rows are flagged "needs manual review".',
      '- 2026 Exam-1 is a scanned photocopy and was transcribed by reading each page image.',
      '- Every question mapped to a 2026–27 chapter (Ch 1–14) was checked against the page image, with a corrected wording, textbook reference, answer and worked solution (tools/manual/ch*_verified.json). Rows still marked "Partially verified" are old-syllabus questions (not in the 2026–27 book), which were not solved.',
      '- Topics removed in the rationalised 2026–27 book are filed as "Not in 2026-27 textbook": polynomial division algorithm, completing the square, graphical solution of quadratics, Pythagoras theorem, areas of similar triangles, area of a triangle from coordinates, complementary-angle ratios, frustum, conversion of solids, ogives, mutually exclusive events, plus the older sets, permutations, progressions other than AP, surds, constructions and networks.',
      '- Type 1 and 2 pairs are found by text similarity (Type 1 also requires identical numbers and operators). Review them before relying on them.',
      '- Frequencies use only the 12 collected papers as the denominator. Model papers are never counted.',
      '- Reproduced question wording is for internal research; check KSEAB/KTBS permissions before publishing paper content.']
open(f'{ROOT}/10_FINAL_RESEARCH/Complete_Mathematics_Research_Report.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('ok', collections.Counter(p['priority'] for p in pri))
