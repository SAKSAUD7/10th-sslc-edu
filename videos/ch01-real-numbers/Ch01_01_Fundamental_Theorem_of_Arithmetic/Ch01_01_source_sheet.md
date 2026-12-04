# ACE · Ch01_01 · The Fundamental Theorem of Arithmetic
Karnataka SSLC Class 10 Mathematics (81-E, English medium), 2026-27 textbook, Part 1, **Chapter 1 Real Numbers**

Teacher-facing source sheet. Every reference below was checked against the files in this repository. Nothing is quoted from memory.

## Where this sits in the Chapter 1 series

| # | File | Topic | Textbook |
|---|---|---|---|
| **1** | **Ch01_01_Fundamental_Theorem_of_Arithmetic** | Primes, factor trees, FTA, uniqueness, "ends in 0" | §1.2, pp. 2–4, Example 1, Ex 1.1 Q1, Q5, Q6 |
| 2 | Ch01_02_HCF_and_LCM_by_Prime_Factorisation | HCF/LCM of two and three numbers | §1.2, Examples 2–4, Ex 1.1 Q2, Q3 |
| 3 | Ch01_03_HCF_x_LCM_Product_Rule | HCF × LCM = a × b, finding the other number | §1.2 p. 4, Example 3, Ex 1.1 Q4 |
| 4 | Ch01_04_HCF_LCM_Word_Problems | Meeting point, tiles, rods, stacks | Ex 1.1 Q7 + LBA bank |
| 5 | Ch01_05_Why_Root_2_is_Irrational | Theorem 1.2, proof by contradiction, √2, √3, √5 | §1.3, Theorems 1.2, 1.3, Example 5, Ex 1.2 Q1 |
| 6 | Ch01_06_Proving_Irrational_Numbers | 5 − √3, 3√2, p ± √q (most repeated 2-mark question) | §1.3, Examples 6, 7, Ex 1.2 Q2, Q3 |

Blueprint 2026-27 (`KARNATAKA_SSLC_MATHEMATICS_2027/04_BLUEPRINT/81E_Blueprint_2026-27.pdf`): Real Numbers carries **5 marks**: one 1-mark question and two 2-mark questions.

## Textbook content used (2026-27 book, Part 1)

| Video scene | Textbook source | Page (printed) |
|---|---|---|
| S3 building numbers from primes 2, 3, 7, 11, 23 (1771, 5313, 8232, 21252) | §1.2 opening | p. 2 |
| S4 factor tree of 32760 = 2³ × 3² × 5 × 7 × 13 | §1.2 | pp. 2–3 |
| S5 Theorem 1.1 wording; Euclid's Elements Book IX Prop. 14; Gauss | Theorem 1.1 and the box | p. 3 |
| S6 "Check whether 4ⁿ can end with the digit zero" | Example 1 | p. 4 |
| S10 7×11×13 + 13 and 7×6×5×4×3×2×1 + 5 are composite | Exercise 1.1 Q6 | p. 5 |
| S11 "Check whether 6ⁿ can end with the digit 0" | Exercise 1.1 Q5 | p. 5 |
| S13 practice Q1: 140, 156, 3825, 5005, 7429 | Exercise 1.1 Q1 | p. 5 |

The 60 = 6 × 10 = 4 × 15 two-tree comparison (S5), the water/salt "atoms" analogy (S1) and the "prime fingerprint" phrase are ACE teaching devices, not textbook content.

## Board-exam questions solved in the video

All from actual SSLC board papers in `KARNATAKA_SSLC_MATHEMATICS_2027/02_PREVIOUS_YEAR_QUESTION_PAPERS/`. The 2026 paper is a scan; its wording was read from the page images.

| Scene | Paper | Q | Marks | Question (as printed) | Answer |
|---|---|---|---|---|---|
| S8 | SSLC 2024 (Exam-1, 02.04.2024) | 11 | 1 | If 200 = 2ᵐ × 5ⁿ, then find the values of m and n. | 200 = 2³ × 5², m = 3, n = 2 |
| S9 | SSLC 2025 (Exam-1, 24.03.2025) | 23 | 2 | According to Fundamental Theorem of Arithmetic, if 40 = xʸ · z, then find the values of x, y and z. | 40 = 2³ · 5, x = 2, y = 3, z = 5 |
| S10 | SSLC 2017 (03.04.2017) | 6 | 1 (MCQ) | ( 7 × 11 × 13 + 13 ) is a / an (A) Composite number (B) Prime number (C) Irrational number (D) Imaginary number | 13 × 78, (A) Composite. Also textbook Ex 1.1 Q6 |
| S12 | SSLC 2026 (Exam-1, 28.03.2026) | 9 | 1 | State the 'fundamental theorem of arithmetic'. | Theorem 1.1 wording |

Order in the video: factorisation-exponent questions first (asked in 2024 and 2025), then the composite-number check, the 6ⁿ textbook question, and the statement.

## Practice list (end of video) with answers for the teacher

| # | Question | Source | Answer |
|---|---|---|---|
| 1 | Express as a product of prime factors: 140, 156, 3825, 5005, 7429 | Textbook Ex 1.1 Q1 | 2²×5×7; 2²×3×13; 3²×5²×17; 5×7×11×13; 17×19×23 |
| 2 | Express 96 as a product of its prime factors | KSEAB LBA Question Bank, Unit 1 Q32 (the bank tags it "June-2019"; that paper is not in this repo, so the tag is not independently verified) | 2⁵ × 3 |
| 3 | Write the smallest number which has only 7 and 3 as its prime factors | KSEAB LBA Question Bank, Unit 1 Q36 | 21 |
| 4 | Check whether 12ⁿ can end with the digit 0 | ACE practice (not from a paper) | 12ⁿ = 2²ⁿ × 3ⁿ, no factor 5, so no |

## Not in the 2026-27 syllabus

Euclid's division lemma/algorithm questions appear in the 2015, 2019, 2020 and 2023 papers (for example 2023 Q4 and the 2020 Q25 OR). Euclid's division lemma is **not** in the 2026-27 textbook, so these questions are deliberately left out of the series.

## Production

Manim CE + Kokoro TTS (voice af_heart), ACE branding, 1920×1080, 30 fps. Source in `source/`: `narration.json`, `ch01_01.py` (scenes S1–S14), shared style `ace_style.py`, `narr.py`, `pad.py`, `assemble.sh`, `render_hq.sh`.
