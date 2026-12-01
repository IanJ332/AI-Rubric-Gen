# DNA — Point-Based Grading Rubric (100 points)

CS50x 2026, Problem Set 6 (Python) · `dna/dna.py`

## Grader notes

- Requirements come from the official specification only. The example reference implementation (`len(sys.argv) != 3` check with a usage `print` and `return`; `csv.DictReader` with `fieldnames[1:]`; whole-file `read()`; a dict of `longest_match` results; `all(int(person[field]) == counts[field] ...)`) is **one** valid solution. Equivalent submissions using `csv.reader` and list indices, `sys.exit(...)`, the distribution-provided `longest_match` unchanged or a self-written equivalent, explicit nested loops instead of `all()`, or helper functions receive full credit.
- The usage-error message wording is the student's choice.
- Do not double-penalize one root-cause bug.

## Test kit

`test.csv`:

```
name,AGATC,AATG
Alice,2,1
Bob,3,2
Charlie,5,1
```

| Sequence file | Correct STR counts | Expected output |
|---|---|---|
| `AGATCAGATCAGATCTTAATGAATG` | AGATC 3, AATG 2 | `Bob` |
| `AGATCAGATCGGAATG` | AGATC 2, AATG 1 | `Alice` |
| `AGATCAGATCTTAGATCAGATCAGATCAATG` | AGATC 3 (total occurrences 5), AATG 1 | `No match` |

Additionally run with a database containing a different STR set (e.g., the distribution's small/large databases and sample sequences, or check50) and with 0, 1, and 3 command-line arguments.

---

### 1. Wrong-argument-count handling — 10 pts
- **10:** Any count other than two arguments prints an error message and stops before processing.
- **5–7:** Message printed but execution continues into a crash, or only some wrong counts are caught.
- **1–4:** Exits without a message or only via an uncaught exception.
- **0:** No check.
- *Feedback:* "Print a usage message and stop when `len(sys.argv) != 3`."

### 2. CSV loaded into memory; STR list from header — 15 pts
- **15:** Reads `sys.argv[1]`; STR names = header columns after `name`; works with any compliant database; counts compared as integers.
- **8–11:** Fragile parsing (e.g., `name` treated as an STR, or a layout breaks indexing).
- **3–6:** STR names hard-coded for one database.
- **0:** CSV not read or file name hard-coded.
- *Feedback:* "Derive the STR names from the CSV's first row."

### 3. Sequence loaded into memory — 10 pts
- **10:** Reads the entire file at `sys.argv[2]` into a string.
- **5–7:** Partial or flawed read affecting some inputs.
- **0:** Not read / hard-coded file name.
- *Feedback:* "Read the full sequence file passed on the command line."

### 4. Longest run of consecutive repeats per STR — 25 pts
- **25:** Correct longest consecutive counts for every STR (third test sequence gives AGATC = 3).
- **15–20:** Consecutive logic with an edge-case bug (end-of-sequence run, off-by-one).
- **5–12:** Total occurrences (`str.count`) or other non-consecutive measure (third test yields `Charlie`).
- **0:** Not computed.
- *Feedback:* "Use `longest_match` (or equivalent) to find the longest *consecutive* run."

### 5. Exact match across all STRs — 25 pts
- **25:** Person matches only if every STR count is equal; correct numeric comparison; all tests pass.
- **15–20:** Flow or type bug failing some cases (stops after first row; prints a name and also `No match`).
- **5–12:** Matches on any one STR or only the first STR (third test yields `Bob`), or string-vs-int comparison means nobody matches.
- **0:** No comparison.
- *Feedback:* "Require all STR counts to match, and convert the CSV strings to integers before comparing."

### 6. Output — 15 pts
- **15:** Exactly the matching name or exactly `No match`, printed once.
- **8–11:** Correct result plus extra text, or altered capitalization (`no match`).
- **3–5:** Multiple result lines (e.g., `No match` per non-matching row).
- **0:** No result printed.
- *Feedback:* "Print only the name, or `No match`."

---

| Criterion | Max |
|---|---|
| 1. Argument count | 10 |
| 2. CSV / STR names | 15 |
| 3. Sequence read | 10 |
| 4. Longest consecutive runs | 25 |
| 5. Exact matching | 25 |
| 6. Output | 15 |
| **Total** | **100** |

If the program crashes on valid input, award at most half credit for criteria 2–6 whose logic is clearly present. Never deduct for diverging from the reference's structure, library choice, or naming.
