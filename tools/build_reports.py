"""Source register, missing documents, verification report, blueprint table and final report."""
import csv, json, os, subprocess, re, collections
import pandas as pd

ROOT = '/home/user/10th-sslc-edu/KARNATAKA_SSLC_MATHEMATICS_2027'
REG = f'{ROOT}/09_SOURCE_REGISTER'
os.makedirs(REG, exist_ok=True)
KN = 'https://sslc.knowledgenest.app/sslc-mathematics-81e'
KS = 'https://karnatakasslc.com/old-question-papers/'


def pages(f):
    m = re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', f], capture_output=True, text=True).stdout)
    return int(m.group(1)) if m else ''


sources = []
def add(path, doc, kind, year, session, url, verification, notes=''):
    full = f'{ROOT}/{path}'
    sources.append({'document': doc, 'category': kind, 'academic_or_exam_year': year, 'session': session, 'medium': 'English',
                    'subject_code': '81-E', 'local_file': path, 'pdf_pages': pages(full) if os.path.exists(full) else '',
                    'size_bytes': os.path.getsize(full) if os.path.exists(full) else '', 'source_url': url,
                    'publisher': 'KTBS' if 'TEXTBOOK' in path else 'KSEAB', 'verification': verification, 'notes': notes})


add('01_CURRENT_TEXTBOOKS/81E_Maths_Part1_2026-27.pdf', 'Mathematics Textbook for Class X, Part I', 'Current textbook', '2026-27', '',
    KN + ' (signed storage link; file 81E_Maths_Part1_2026-27.pdf)', 'Partially verified',
    'Opens correctly; English; contents = Ch 1–7 + Appendix A1. The PDF itself shows a reprint history ending Nov 2021 and no "2026-27" or "81E" printed; '
    'academic year comes from the hosting page label. The 2026-27 KSEAB blueprint chapter list matches this book. textbooks.karnataka.gov.in was unreachable from this machine.')
add('01_CURRENT_TEXTBOOKS/81E_Maths_Part2_2026-27.pdf', 'Mathematics Textbook for Class X, Part II', 'Current textbook', '2026-27', '',
    KN + ' (signed storage link; file 81E_Maths_Part2_2026-27.pdf)', 'Partially verified', 'Opens correctly; Ch 8–14 + Appendix A2 + Answers. Same caveat as Part 1.')
add('04_BLUEPRINT/81E_Blueprint_2026-27.pdf', 'Chapter-wise marks distribution of Mathematics (81EK), SSLC Examination 2026-27', 'Blueprint', '2026-27', '',
    KN, 'Verified', 'Title on the document says 2026-27; 38 questions, 80 marks.')
add('03_QUESTION_BANKS/81E_LBA_Question_Bank.pdf', 'KSEAB LBA question bank, Mathematics 81E', 'Question bank', '2026-27 (per hosting page)', '',
    KN, 'Partially verified', 'Downloaded and indexed in the register only; its questions are NOT yet extracted into the database.')
for i in range(1, 5):
    add(f'05_MODEL_PAPERS_2026_27/81E_MQP_{i}.pdf', f'KSEAB Model Question Paper {i}', 'Model paper (NOT a board exam)', '2026-27', '', KN, 'Partially verified',
        'Kept separate from board papers; not used in frequency counts.')
    add(f'05_MODEL_PAPERS_2026_27/81E_MA_{i}.pdf', f'KSEAB Model Answers {i}', 'Model answers (NOT a board exam)', '2026-27', '', KN, 'Partially verified', '')
PAPERS = json.load(open(f'{ROOT}/09_SOURCE_REGISTER/papers_meta.json'))
for y, m in sorted(PAPERS.items()):
    add(f"02_PREVIOUS_YEAR_QUESTION_PAPERS/{m['file']}", f'SSLC Mathematics question paper {y}', 'Actual board examination', y, f"{m['session']} ({m['date']})",
        f"https://drive.google.com/file/d/{m['drive']}/view (linked from {KS})", 'Verified',
        f"Header checked: code 81-E, English medium, {m['version']}." + (' Scanned photocopy, transcribed manually.' if y == '2026' else ''))
add('02_PREVIOUS_YEAR_QUESTION_PAPERS/2026/SSLC_2026_Maths_81E_Exam1_KeyAnswer.pdf', 'SSLC 2026 Exam-1 Mathematics key answers', 'Official answer key', '2026',
    'Exam-1', f'https://drive.google.com/file/d/1tHetXLjJPOK8eI8Dt41iJIej6tbJohFj/view (linked from {KS})', 'Partially verified', 'Mostly scanned; not yet cross-checked against our solutions.')

missing = [
 ('2024 Exam-2 Mathematics 81-E (18 June 2024)', 'https://kseeb.karnataka.gov.in/QP/SSLC2024_EXAM2_QP', 'Official site resets connections from this cloud machine (not a login wall). Please download it and upload the PDF.'),
 ('2024 Exam-3 Mathematics 81-E (8 Aug 2024)', 'https://kseeb.karnataka.gov.in/QP/SSLC2024_EXAM3_QP', 'Same as above.'),
 ('2025 Exam-2 Mathematics 81-E (27 May 2025)', 'https://kseeb.karnataka.gov.in/QP/SSLC2025_EXAM2_QP', 'Same as above.'),
 ('2025 Exam-3 Mathematics 81-E (9 July 2025)', 'https://kseeb.karnataka.gov.in/QP/SSLC2025_EXAM3_QP', 'Same as above.'),
 ('2026 Exam-2 Mathematics 81-E paper and key (21 May 2026)', 'https://kseeb.karnataka.gov.in/QP2026/SSLC2026Exam_QPNew', 'Same as above.'),
 ('2015–2023 supplementary (June/July) Mathematics 81-E papers', 'https://kseab.karnataka.gov.in/new-page/SSLC%20QUESTION%20PAPERS/en', 'No accessible copy found; official site unreachable from here.'),
 ('2015–2025 official key answers / marking schemes', 'https://kseab.karnataka.gov.in/', 'Not found in the accessible archives (only 2026 Exam-1 key found).'),
 ('2015 CCE RF (fresher) version of the 2015 paper', KS, 'Archive copy is the CCE RR (Regular Repeater) version.'),
 ('KSEAB exhaustive chapter-wise question bank 2026-27', 'https://kseeb.karnataka.gov.in/QP2026/ExhaustiveQuestionBankSSLCnew', 'Official site unreachable from here; please upload if needed.'),
 ('KTBS official textbook portal copy (for edition cross-check)', 'https://textbooks.karnataka.gov.in/', 'Official site unreachable from here; textbook taken from sslc.knowledgenest.app.'),
]
miss_rows = [{'missing_document': a, 'where_it_should_be': b, 'reason_and_next_step': c, 'status': 'Pending'} for a, b, c in missing]

Q = list(csv.DictReader(open(f'{ROOT}/06_EXTRACTED_QUESTION_PAPERS/All_Questions.csv', encoding='utf-8')))
stat = collections.Counter(r['verification_status'] for r in Q)
by_paper = []
for y in sorted({r['year'] for r in Q}):
    rs = [r for r in Q if r['year'] == y]
    by_paper.append({'year': y, 'session': rs[0]['session'], 'questions': len({r['question_no'] for r in rs}), 'records_incl_OR': len(rs),
                     'marks_total_main': sum(int(r['marks']) for r in rs if r['sub_question'] != 'OR alternative'),
                     'verified': sum(r['verification_status'].startswith('Verified') for r in rs),
                     'partially_verified': sum('wording from text layer' in r['verification_status'] for r in rs),
                     'needs_manual_review': sum('needs manual review' in r['verification_status'] for r in rs),
                     'not_in_2026_27_textbook': sum(r['chapter_2026_27'].startswith('Not') for r in rs),
                     'mapping_needs_review': sum(r['chapter_2026_27'].startswith('Topic') for r in rs)})

# year-wise availability table
avail = []
for y in range(2015, 2027):
    have = [s for s in sources if s['category'] == 'Actual board examination' and str(s['academic_or_exam_year']) == str(y)]
    expected = {2024: 'Exam-1, Exam-2, Exam-3', 2025: 'Exam-1, Exam-2, Exam-3', 2026: 'Exam-1, Exam-2'}.get(y, 'Annual + supplementary')
    avail.append({'year': y, 'sessions_held': expected, 'collected': have[0]['session'] if have else 'none',
                  'missing': {2024: 'Exam-2, Exam-3', 2025: 'Exam-2, Exam-3', 2026: 'Exam-2'}.get(y, 'Supplementary'),
                  'coverage': 'partial'})

bp = [
 (1, 'Real Numbers', 1, 2, 0, 0, 0), (2, 'Polynomials', 2, 0, 1, 0, 0), (3, 'Pair of Linear Equations in Two Variables', 2, 1, 0, 1, 0),
 (4, 'Quadratic Equations', 1, 1, 1, 0, 0), (5, 'Arithmetic Progressions', 2, 1, 0, 1, 0), (6, 'Triangles', 2, 0, 1, 1, 0),
 (7, 'Circles', 0, 1, 1, 0, 0), (8, 'Coordinate Geometry', 1, 1, 1, 0, 0), (9, 'Introduction to Trigonometry', 1, 1, 1, 0, 0),
 (10, 'Some Applications of Trigonometry', 0, 0, 0, 1, 0), (11, 'Surface Areas and Volumes', 2, 0, 0, 0, 1),
 (12, 'Areas Related to Circles', 0, 0, 1, 0, 0), (13, 'Statistics', 1, 0, 1, 0, 0), (14, 'Probability', 1, 0, 1, 0, 0)]
TB = {'Real Numbers': 1, 'Polynomials': 2, 'Pair of Linear Equations in Two Variables': 3, 'Quadratic Equations': 4, 'Arithmetic Progressions': 5,
      'Triangles': 6, 'Coordinate Geometry': 7, 'Introduction to Trigonometry': 8, 'Some Applications of Trigonometry': 9, 'Circles': 10,
      'Areas Related to Circles': 11, 'Surface Areas and Volumes': 12, 'Statistics': 13, 'Probability': 14}
bp_rows = [{'blueprint_row': r, 'chapter': c, 'textbook_chapter_no': TB[c], '1_mark_qns': a, '2_mark_qns': b, '3_mark_qns': d, '4_mark_qns': e, '5_mark_qns': f,
            'total_qns': a + b + d + e + f, 'total_marks': a + 2 * b + 3 * d + 4 * e + 5 * f} for r, c, a, b, d, e, f in bp]
assert sum(r['total_marks'] for r in bp_rows) == 80 and sum(r['total_qns'] for r in bp_rows) == 38
pd.DataFrame(bp_rows).to_csv(f'{ROOT}/04_BLUEPRINT/Blueprint_2026_27_extracted.csv', index=False)

with pd.ExcelWriter(f'{REG}/Source_Links.xlsx') as xw:
    pd.DataFrame(sources).to_excel(xw, sheet_name='Sources', index=False)
    pd.DataFrame(avail).to_excel(xw, sheet_name='Year_Wise_Availability', index=False)
pd.DataFrame(sources).to_csv(f'{REG}/Source_Links.csv', index=False)
pd.DataFrame(miss_rows).to_csv(f'{REG}/Missing_Documents.csv', index=False)
pd.DataFrame(miss_rows).to_excel(f'{REG}/Missing_Documents.xlsx', index=False)
with pd.ExcelWriter(f'{REG}/Verification_Report.xlsx') as xw:
    pd.DataFrame(by_paper).to_excel(xw, sheet_name='By_Paper', index=False)
    pd.DataFrame([{'status': k, 'records': v} for k, v in stat.most_common()]).to_excel(xw, sheet_name='By_Status', index=False)
pd.DataFrame(by_paper).to_csv(f'{REG}/Verification_Report.csv', index=False)
pd.DataFrame(bp_rows).to_excel(f'{ROOT}/04_BLUEPRINT/Blueprint_2026_27_extracted.xlsx', index=False)
for name in ['Complete_Chapter_Index', 'Complete_Topic_Index', 'Textbook_Examples', 'Textbook_Exercises', 'Textbook_Theorems']:
    pd.read_csv(f'{ROOT}/05_EXTRACTED_TEXTBOOK_DATA/{name}.csv').to_excel(f'{ROOT}/05_EXTRACTED_TEXTBOOK_DATA/{name}.xlsx', index=False)
json.dump({'sources': len(sources), 'missing': len(miss_rows), 'status': stat, 'by_paper': by_paper}, open(f'{REG}/report_stats.json', 'w'), indent=1)
print(len(sources), 'sources;', len(miss_rows), 'missing;', dict(stat))
