# Grading Rubric — CS50x 2026 Problem Set 6: DNA (Python)

**Format:** Point-based analytic rubric · **Total:** 100 points
**Submission:** `dna.py` in `dna/`

## Requirements drawn from the specification

1. Usage: `python dna.py <database.csv> <sequence.txt>`. With the wrong number of command-line arguments, print an error message of the student's choice (using `print`). With the correct number, the files may be assumed valid.
2. Open the CSV and read it into memory. The first row holds column names: `name`, then the STR sequences.
3. Open the DNA sequence file and read it into memory.
4. For each STR in the CSV header, compute the longest run of consecutive repeats in the sequence (the provided `longest_match` helper does this).
5. If the STR counts match **exactly** any individual's row, print that individual's name; otherwise print `No match`. (At most one individual will match.)

Any correct implementation is acceptable: `csv.reader` or `csv.DictReader`, lists or dictionaries, using the provided `longest_match` or a student-written equivalent, `sys.exit` or `return` after the usage error, any loop structure, or helper functions.

## Grader test kit

Create `test.csv`:

```
name,AGATC,AATG
Alice,2,1
Bob,3,2
Charlie,5,1
```

| Sequence file contents | Expected output | What it catches |
|---|---|---|
| `AGATCAGATCAGATCTTAATGAATG` | `Bob` | basic matching (AGATC run 3, AATG run 2) |
| `AGATCAGATCGGAATG` | `Alice` | basic matching (2, 1) |
| `AGATCAGATCTTAGATCAGATCAGATCAATG` | `No match` | longest **consecutive** run is 3 (total occurrences is 5 → wrongly `Charlie`); matching only the first STR → wrongly `Bob` |

Also run with a second database that has a different number and set of STR columns (e.g., the course's `small.csv` and `large.csv` with their sample sequences) to confirm STR names are read from the header rather than hard-coded, and use the official check50 tests where available. Argument tests: `python dna.py`, `python dna.py test.csv`, and `python dna.py a b c` must each print an error message.

---

## Criterion 1 — Command-line argument check (10 points)

| Credit | Evidence |
|---|---|
| **10** | Exactly two arguments are required; with 0, 1, or 3+ arguments the program prints an error message (any wording) and does not proceed to read files or print a result. |
| **5–7** | Error is detected but handled imperfectly: e.g., message printed but execution continues and then crashes, or only the "too few" case is caught. |
| **1–4** | No message, but the program terminates (e.g., silent exit) or the error appears only as an uncaught exception traceback. |
| **0** | No check; wrong argument counts crash or behave unpredictably. |

*Feedback:* "Check `len(sys.argv)` and print a usage message when it isn't 3."

## Criterion 2 — Reading the CSV database and STR names (15 points)

| Credit | Evidence |
|---|---|
| **15** | The CSV file named by the first argument is opened and its rows loaded; STR names are taken from the header row (all columns after `name`), so the program works with databases that have different STR columns. Counts are converted to integers (or compared consistently as strings of the computed integer). |
| **8–11** | CSV is read correctly but with a limitation: e.g., the `name` column is accidentally treated as an STR, or one database layout fails due to fragile indexing. |
| **3–6** | STR names are hard-coded for one database (works for one CSV, fails for another). |
| **0** | CSV not read, or file name hard-coded instead of taken from `sys.argv`. |

*Feedback:* "Read the STR names from the first row of the CSV rather than typing them in."

## Criterion 3 — Reading the DNA sequence (10 points)

| Credit | Evidence |
|---|---|
| **10** | The text file named by the second argument is opened and its contents read into memory as a string. |
| **5–7** | Read with a flaw that affects some inputs (e.g., reads only part of the file). |
| **0** | Not read, or file name hard-coded. |

*Feedback:* "Use `sys.argv[2]` for the sequence file and read its whole contents."

## Criterion 4 — Longest consecutive run for each STR (25 points)

| Credit | Evidence |
|---|---|
| **25** | For every STR in the header, the maximum number of **consecutive** repeats is computed (via the provided `longest_match` or an equivalent correct implementation). The `No match` test sequence yields AGATC = 3, not 5. |
| **15–20** | Consecutive runs computed, but with an edge-case bug (e.g., misses a run at the very end of the sequence, or off-by-one on the count). |
| **5–12** | Counts total, non-consecutive occurrences (e.g., `str.count`), or only runs starting at the first occurrence. |
| **0** | No STR computation. |

*Feedback:* "STR counts are the *longest consecutive* run, not the total number of times the STR appears."

## Criterion 5 — Exact profile matching (25 points)

| Credit | Evidence |
|---|---|
| **25** | An individual matches only if **every** STR count equals the computed value; types are compared correctly (e.g., `int(row[str]) == count`). Correct for all test cases, including the `No match` sequence. |
| **15–20** | Matching logic correct but with a type or flow bug that fails some cases (e.g., stops checking after the first person, or prints a match and then also `No match`). |
| **5–12** | Matches when **any** (or only the first) STR agrees, or compares strings to integers so no one ever matches. |
| **0** | No comparison logic. |

*Feedback:* "A person matches only when all of their STR counts equal the sequence's counts."

## Criterion 6 — Output (15 points)

| Credit | Evidence |
|---|---|
| **15** | Prints exactly the matching individual's name, or exactly `No match` when no one matches; one result line per run. |
| **8–11** | Correct result with extra text (e.g., `Match: Bob`, `no match`, or printing the counts too). |
| **3–5** | Prints multiple results (e.g., `No match` for every non-matching person). |
| **0** | No result printed. |

*Feedback:* "Print only the name, or `No match` exactly as written."

---

## Score summary

| Criterion | Points |
|---|---|
| 1. Argument count check | 10 |
| 2. CSV and STR names | 15 |
| 3. Sequence file | 10 |
| 4. Longest consecutive runs | 25 |
| 5. Exact matching | 25 |
| 6. Output | 15 |
| **Total** | **100** |

A program that fails to run on valid input earns at most half credit for criteria 2–6 where the logic is clearly present in the code. Do not deduct for: wording of the usage message, `csv.reader` vs `DictReader`, using or rewriting `longest_match`, `sys.exit` vs `return`, data-structure choice, or helper-function structure.
