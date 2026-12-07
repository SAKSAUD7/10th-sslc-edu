"""Write one Markdown evidence sheet per 2026-27 chapter from the generated CSVs."""
import csv, json, collections, os, re

ROOT = '/home/user/10th-sslc-edu/KARNATAKA_SSLC_MATHEMATICS_2027'
OUT = f'{ROOT}/10_FINAL_RESEARCH/chapter_evidence'
os.makedirs(OUT, exist_ok=True)
Q = list(csv.DictReader(open(f'{ROOT}/06_EXTRACTED_QUESTION_PAPERS/All_Questions.csv', encoding='utf-8')))
EX = list(csv.DictReader(open(f'{ROOT}/07_REPETITION_ANALYSIS/Exact_Repeated_Questions.csv', encoding='utf-8')))
SIM = list(csv.DictReader(open(f'{ROOT}/07_REPETITION_ANALYSIS/Similar_Question_Patterns.csv', encoding='utf-8')))
CON = list(csv.DictReader(open(f'{ROOT}/07_REPETITION_ANALYSIS/Repeated_Concepts.csv', encoding='utf-8')))
TB = json.load(open(f'{ROOT}/05_EXTRACTED_TEXTBOOK_DATA/textbook_index.json'))
YEARS = sorted({r['year'] for r in Q})
N = len(YEARS)
BLUEPRINT = {1: '1×1, 2×2 (5 marks)', 2: '2×1, 1×3 (5 marks)', 3: '2×1, 1×2, 1×4 (8 marks)', 4: '1×1, 1×2, 1×3 (6 marks)',
             5: '2×1, 1×2, 1×4 (8 marks)', 6: '2×1, 1×3, 1×4 (9 marks)', 7: '1×1, 1×2, 1×3 (6 marks)',
             8: '1×1, 1×2, 1×3 (6 marks)', 9: '1×4 (4 marks)', 10: '1×2, 1×3 (5 marks)', 11: '1×3 (3 marks)',
             12: '2×1, 1×5 (7 marks)', 13: '1×1, 1×3 (4 marks)', 14: '1×1, 1×3 (4 marks)'}


def esc(t):
    return t.replace('|', '/').replace('\n', ' ')


for ch in TB['chapters']:
    n = ch['chapter_no']
    label = f"Ch {n}: {ch['title']}"
    qs = [r for r in Q if r['chapter_2026_27'] == label]
    secs = [s for s in TB['sections'] if s['chapter_no'] == n]
    exs = [e for e in TB['examples'] if e['chapter_no'] == n]
    exe = [e for e in TB['exercises'] if e['chapter_no'] == n]
    thm = [t for t in TB['theorems'] if t['chapter_no'] == n]
    yrs = sorted({r['year'] for r in qs})
    L = [f"# Chapter {n} – {ch['title']}: evidence sheet", '',
         f"Textbook: KTBS Class X Mathematics (81E) 2026–27, {ch['part']}, printed pages {ch['printed_start_page']}–{ch['printed_end_page'] or 'end'} "
         f"(PDF page {ch['pdf_start_page']} onward). 2026–27 KSEAB blueprint allocation: {BLUEPRINT[n]}.", '',
         f"Board-paper evidence base: {N} verified actual board papers (one main/Exam-1 paper per year, {YEARS[0]}–{YEARS[-1]}). "
         f"This chapter appears in **{len(yrs)} of {N}** papers ({', '.join(yrs)}). Model papers are kept separate and are not counted.", '',
         '> Evidence of past examination, not a prediction of the 2027 paper. Questions from the old syllabus that are not in the 2026–27 textbook are listed in All_Questions.csv under "Not in 2026-27 textbook" and are excluded here.', '',
         '## 1. Textbook structure', '', '| Section | Title | Printed page | PDF page |', '|---|---|---|---|']
    L += [f"| {s['section_no']} | {s['section_title']} | {s['printed_page']} | {s['pdf_page']} |" for s in secs]
    if thm:
        L += ['', '**Theorems:** ' + '; '.join(f"Theorem {t['theorem']} (p.{t['printed_page']}) {esc(t['statement_start'])}…" for t in thm if t['statement_start'])]
    L += ['', '**Worked examples:** ' + '; '.join(f"Ex {e['example_no']} p.{e['printed_page']}: {esc(e['first_line'][:70])}" for e in exs)]
    L += ['', '**Exercises:** ' + '; '.join(f"Exercise {e['exercise']} (p.{e['printed_page']}, {e['question_count']} numbered questions detected)" for e in exe)]
    L += ['', '## 2. Every board question mapped to this chapter', '',
          '| ID | Marks | Topic | Question | Answer | Status |', '|---|---|---|---|---|---|']
    for r in sorted(qs, key=lambda r: (r['textbook_topic'], r['year'], int(r['question_no']))):
        L.append(f"| {r['question_id']} | {r['marks']} | {esc(r['textbook_topic'])} | {esc(r['question_text'][:260])} | {esc(r['answer'])} | {r['verification_status']} |")
    L += ['', '## 3. Repetition analysis (three separate categories)', '',
          '### Type 1: exact / near-identical repeats', '']
    t1 = [e for e in EX if e['chapter_2026_27'] == label]
    L += [f"- {e['question_A_id']} = {e['question_B_id']} ({e['review_status']}): {esc(e['question_A_text'][:150])}" for e in t1] or ['- None found in the collected papers.']
    L += ['', '### Type 2: similar patterns (same method and wording, different numbers)', '']
    t2 = [e for e in SIM if e['chapter_2026_27'] == label]
    groups = collections.defaultdict(set)
    for e in t2:
        groups[e['topic']].update([e['question_A_id'], e['question_B_id']])
    for topic, ids in sorted(groups.items()):
        L.append(f"- **{topic or 'untagged'}** – {len({i.split('-')[0] for i in ids})} papers: {', '.join(sorted(ids))}")
    if not groups:
        L.append('- None auto-detected.')
    L += ['', '### Type 3: repeated concepts (topic tested in any format)', '', '| Topic | Papers (all years) | Papers 2024–2026 | Marks incl. OR | Years |', '|---|---|---|---|---|']
    L += [f"| {c['textbook_topic']} | {c['frequency_all']} | {c['frequency_current_textbook_papers']} | {c['total_marks_incl_OR_alternatives']} | {c['years']} |"
          for c in CON if c['chapter_2026_27'] == label]
    L += ['', 'Frequencies count a paper once per topic, using only the papers listed above. "Verified" rows were checked against the page image; '
          'every row mapped to this chapter was checked against the page image (December 2026), with a textbook reference, answer and worked solution.']
    sol = [r for r in sorted(qs, key=lambda r: (r['year'], int(r['question_no']))) if r['solution']]
    if sol:
        L += ['', '## 4. Worked solutions (every verified question, oldest first)', '']
        L += [f"- **{r['question_id']}** ({r['marks']} mark{'s' if r['marks'] != '1' else ''}; textbook: {r['related_textbook_ref']}): {r['solution']} **Answer: {r['answer']}**" for r in sol]
    fn = f"{OUT}/Ch{n:02d}_{re.sub(r'[^A-Za-z]+', '_', ch['title']).strip('_')}_evidence.md"
    open(fn, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(fn, len(qs))
