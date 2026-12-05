# DNA — Level-Based Analytic Rubric

CS50x 2026 · Problem Set 6 (Python) · `dna/dna.py`

Levels: **Meets Expectations (ME)** · **Partially Meets Expectations (PME)** · **Does Not Meet Expectations (DNME)**

## Treatment of the reference implementation

The example solution (argument check with `print` and `return`, `csv.DictReader` with `fieldnames[1:]`, `read()` for the sequence, a dictionary of `longest_match` results, and `all(...)` for matching) is **one** valid approach. Using `csv.reader`, list indexing, `sys.exit`, nested loops or flags instead of `all()`, the provided `longest_match` or a rewritten equivalent, and any helper decomposition all meet expectations when behavior matches the specification. Error-message wording is the student's choice.

## Evidence kit

`test.csv`:

```
name,AGATC,AATG
Alice,2,1
Bob,3,2
Charlie,5,1
```

| Sequence | Expected | Notes |
|---|---|---|
| `AGATCAGATCAGATCTTAATGAATG` | `Bob` | counts 3, 2 |
| `AGATCAGATCGGAATG` | `Alice` | counts 2, 1 |
| `AGATCAGATCTTAGATCAGATCAGATCAATG` | `No match` | consecutive AGATC = 3 (total 5); AATG = 1 |

Also test a database with different STR columns (distribution data or check50) and run with 0, 1, and 3 arguments.

---

### 1. Argument-count validation

| Level | Evidence |
|---|---|
| **ME** | Wrong number of arguments → error message printed, no further processing. |
| **PME** | Incomplete handling: message then crash, some wrong counts uncaught, or silent exit. |
| **DNME** | No check; traceback or undefined behavior. |

Feedback: "Check `len(sys.argv)` before opening any files."

### 2. Database loading and STR discovery

| Level | Evidence |
|---|---|
| **ME** | CSV from `sys.argv[1]` read; STRs taken from header after `name`; works across databases. |
| **PME** | Read correctly but parsing fragile (e.g., `name` treated as STR). |
| **DNME** | STRs or file name hard-coded, or CSV unread. |

Feedback: "Let the CSV header tell you which STRs to examine."

### 3. Sequence loading

| Level | Evidence |
|---|---|
| **ME** | Entire file from `sys.argv[2]` read into memory. |
| **PME** | Partial or flawed read. |
| **DNME** | Not read or hard-coded path. |

Feedback: "Read the whole sequence file."

### 4. Longest consecutive STR runs

| Level | Evidence |
|---|---|
| **ME** | Correct longest consecutive count for each STR (AGATC = 3 in the third sequence). |
| **PME** | Consecutive logic with an edge-case error. |
| **DNME** | Total occurrences or other incorrect measure; or no computation. |

Feedback: "STR counts are longest unbroken runs."

### 5. Exact profile match

| Level | Evidence |
|---|---|
| **ME** | Match requires all STR counts equal (integer comparison); all three tests correct. |
| **PME** | Mostly correct but flow/type issue fails some cases. |
| **DNME** | Any-STR or first-STR matching, string/int mismatch preventing all matches, or no matching. |

Feedback: "Every STR count must agree for a match."

### 6. Output

| Level | Evidence |
|---|---|
| **ME** | Exactly the name or `No match`, printed once. |
| **PME** | Correct result with extra/altered text or repeated lines. |
| **DNME** | Nothing printed. |

Feedback: "Print just the name or `No match`."

---

## Summary rating

- **ME:** Criteria 2–6 at ME; criterion 1 at ME or PME.
- **PME:** Runs on valid input and prints a result; any PME, or one DNME outside criteria 4 and 5.
- **DNME:** Fails on valid input, or criterion 4 or 5 at DNME.

Structural differences from the reference are never evidence for a lower level.
