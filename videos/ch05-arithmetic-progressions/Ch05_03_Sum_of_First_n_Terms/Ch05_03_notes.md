# Ch05_03 · Sum of the First n Terms of an AP

Runtime is 9:35, at 1080p30. ACE style. Source: `source/ch05_03.py`.

## Parts
0. Intro and agenda
1. Shakila's money box (textbook §5.4) and Gauss's pairing trick: 1 + 2 + … + 100 = 50 × 101 = 5050
2. The formula seen with bars: 2, 5, 8, 11, 14 plus a reversed copy make a rectangle, so 2S = n(a + l). Both forms: Sₙ = n/2 [2a + (n − 1)d] and Sₙ = n/2 (a + l)
3. Which formula to use. SSLC 2026 Q10 (write Sₙ = n/2 (a + aₙ)), Textbook Example 11 (−979), Example 14 (500500 and n(n + 1)/2), SSLC 2022 Q19 OR (210), Shakila's answer ₹12600
4. Board exam corner (see below)
5. Three common mistakes
6. Practice
7. Recap and what's next

## Board questions used
In the 12 board papers checked (one main paper per year, 2015–2026), "find the sum of the first 20 terms" came in 6 papers, and the same question for 10 terms came in 2 more. This is past evidence, not a prediction.

| Paper | Q | Marks | Answer |
|---|---|---|---|
| SSLC 2026 | 19 | 2 | 5, 8, 11 … 20 terms = 670 |
| SSLC 2025 Exam-1 | 21 | 2 | 5, 9, 13 … 20 terms = 860 |
| SSLC 2024 Exam-1 | 19 | 2 | 1, 5, 9 … 20 terms = 780 |
| SSLC 2022 | 19 | 2 | 10, 15, 20 … 20 terms = 1150 |
| SSLC 2022 | 19 OR | 2 | first 20 positive integers = 210 |
| SSLC 2019 | 15 | 2 | 2 + 7 + 12 … 20 terms = 990 |
| SSLC 2016 | 30 | 2 | 4 + 7 + 10 … 20 terms = 650 |
| SSLC 2018 | 16 | 2 | 3 + 7 + 11 … 10 terms = 210 |
| SSLC 2020 | 18 | 2 | 5 + 8 + 11 … 10 terms = 185 |
| SSLC 2026 | 10 | 1 | Sₙ = n/2 (a + aₙ) |

The step-mark chips are labelled "typical step marking". They are not the official key.

## Practice answers
- Ex 5.3 Q1(i): 2, 7, 12 … 10 terms = 5[4 + 45] = 245
- Ex 5.3 Q1(ii): −37, −33, −29 … 12 terms = 6[−74 + 44] = −180
- Ex 5.3 Q2(ii): 34 + 32 + … + 10 has n = 13, sum = 13/2 × 44 = 286
- Ex 5.3 Q12: first 40 multiples of 6 = 20[12 + 234] = 4920
- Ex 5.3 Q13: first 15 multiples of 8 = 15/2 × (8 + 120) = 960
- Model 2020-21 Q18: 3, 8, 13 … 20 terms = 10[6 + 95] = 1010
