# Grading Rubric — CS50x 2026 Problem Set 6: Readability (Python)

**Format:** Point-based analytic rubric · **Total:** 100 points
**Submission:** `readability.py` in `sentimental-readability/`

## Requirements drawn from the specification

- Get text with `get_string`; print the answer with `print`.
- Count **letters** (only `a`–`z` and `A`–`Z`), **words** (sequences of characters separated by spaces), and **sentences** (each `.`, `!`, or `?` ends one).
- Compute the Coleman-Liau index `0.0588 * L - 0.296 * S - 15.8`, where L = letters per 100 words and S = sentences per 100 words.
- Print `Grade X` with X rounded to the nearest integer; print `Grade 16+` when the index is 16 or higher; print `Before Grade 1` when the index is below 1.

Any correct implementation is acceptable: character loops, `str.isalpha()` restricted to ASCII, comparisons like `'a' <= c <= 'z'`, regular expressions, `str.split()` or counting spaces, `sum()` with generators, helper functions, etc.

## Suggested test texts (computed with the specification's definitions)

| Text | Letters / Words / Sentences | Index | Expected output |
|---|---|---|---|
| `The cat sat. The dog ran. We hid.` | 23 / 8 / 3 | ≈ −10.0 | `Before Grade 1` |
| `I like to play outside with my friends. We run, jump, and laugh until dinner time.` | 63 / 16 / 2 | ≈ 3.65 | `Grade 4` |
| `My brother likes to read books about space and stars. He wants to visit the moon someday, and he practices drawing rockets every afternoon.` | 113 / 24 / 2 | ≈ 9.42 | `Grade 9` |
| `Comprehensive environmental regulations, implemented incrementally across numerous jurisdictions, fundamentally transformed industrial manufacturing methodologies throughout the twentieth century.` | 177 / 17 / 1 | ≈ 43.7 | `Grade 16+` |

Graders may additionally use the course's official check50 tests.

---

## Criterion 1 — Input and output mechanics (5 points)

| Credit | Evidence |
|---|---|
| **5** | Text read with `get_string`; result displayed with `print`. |
| **2–3** | Another input function is used (e.g., `input()`), otherwise working. |
| **0** | No user input (text hard-coded) or nothing printed. |

*Feedback:* "Use `get_string` from the CS50 library to read the text, as specified."

## Criterion 2 — Letter count (15 points)

| Credit | Evidence |
|---|---|
| **15** | Counts exactly the characters A–Z and a–z; spaces, digits, and punctuation (including apostrophes, commas, periods) are excluded. Test outputs match. |
| **8–11** | Counts letters but also includes some non-letters (e.g., punctuation or digits), shifting results on punctuated texts (e.g., the `Grade 4` text above yields `Grade 5`). |
| **3–6** | Counts only one case (lowercase or uppercase), or counts all characters. |
| **0** | No letter count. |

*Feedback:* "Only alphabetic characters count as letters—exclude commas, periods, and apostrophes."

## Criterion 3 — Word count (15 points)

| Credit | Evidence |
|---|---|
| **15** | Words are sequences separated by spaces; counts match for the test texts (e.g., 8, 16, 24, 17). Either splitting on whitespace or counting spaces + 1 is acceptable. |
| **8–11** | Off by one consistently (e.g., counting spaces without adding 1). |
| **3–6** | Words defined in a way that contradicts the spec (e.g., splitting on punctuation so `run,` counts as extra words, or counting only letters-only tokens). |
| **0** | No word count. |

*Feedback:* "Any run of characters between spaces is a word; with single spaces, words = spaces + 1."

## Criterion 4 — Sentence count (15 points)

| Credit | Evidence |
|---|---|
| **15** | Every occurrence of `.`, `!`, or `?` is counted as a sentence end. |
| **8–11** | One of the three terminators is missed (e.g., `?` ignored). |
| **3–6** | Sentences counted by some unrelated rule (e.g., by lines or by capital letters). |
| **0** | No sentence count. |

*Feedback:* "Periods, exclamation points, and question marks each mark the end of a sentence."

## Criterion 5 — Coleman-Liau computation (20 points)

| Credit | Evidence |
|---|---|
| **20** | Uses `0.0588 * L - 0.296 * S - 15.8` with L = letters / words × 100 and S = sentences / words × 100, using floating-point (true) division. |
| **12–15** | Formula correct but uses integer division (`//`) or truncates L or S prematurely, causing wrong grades for some inputs. |
| **5–10** | L and S not scaled per 100 words, or a coefficient/sign is wrong. |
| **0** | Formula absent or unrelated. |

*Feedback:* "L and S are averages per 100 words—multiply the ratios by 100 and keep them as floats."

## Criterion 6 — Rounding and `Grade X` output (15 points)

| Credit | Evidence |
|---|---|
| **15** | For indices from 1 to below 16, prints exactly `Grade X` with X the nearest integer (e.g., 3.65 → `Grade 4`, 9.42 → `Grade 9`). Any standard rounding method is acceptable; tie-breaking at exactly .5 is not penalized. |
| **8–11** | Truncates instead of rounding (3.65 → `Grade 3`), or output text has a minor formatting deviation (e.g., `grade 4`, `Grade: 4`, `Grade 4.0`). |
| **0–5** | Prints only the number or unrelated text. |

*Feedback:* "Round the index to the nearest whole number and print it as `Grade X`."

## Criterion 7 — Boundary outputs `Grade 16+` and `Before Grade 1` (15 points)

| Credit | Evidence |
|---|---|
| **15** | Index ≥ 16 prints exactly `Grade 16+`; index < 1 prints exactly `Before Grade 1`. Whether the threshold is tested on the raw or rounded index is accepted either way, since the outputs coincide except for indices in [0.5, 1) and [15.5, 16), which the specification does not disambiguate. |
| **8–10** | One boundary case is handled correctly and the other is missing or wrong. |
| **3–5** | Boundaries attempted but text is wrong (e.g., `Grade 16 +`, `Before grade 1`) or thresholds clearly off (e.g., `> 16`, so index 16.2 rounds to `Grade 16`). |
| **0** | No boundary handling (prints `Grade 44` or `Grade -10`). |

*Feedback:* "Very high indices must print `Grade 16+`, and indices below 1 print `Before Grade 1`, exactly as written."

---

## Score summary

| Criterion | Points |
|---|---|
| 1. `get_string` / `print` | 5 |
| 2. Letters | 15 |
| 3. Words | 15 |
| 4. Sentences | 15 |
| 5. Coleman-Liau formula | 20 |
| 6. Rounding and `Grade X` | 15 |
| 7. `Grade 16+` / `Before Grade 1` | 15 |
| **Total** | **100** |

A program that does not run (syntax error, crash on ordinary input) earns credit only for criteria whose logic is clearly present in the code, at most half credit each. Do not deduct for code structure, helper functions, counting technique, or variable names.
