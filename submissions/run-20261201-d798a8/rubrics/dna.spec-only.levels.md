# DNA — Level-Based Analytic Rubric

CS50x 2026 · Problem Set 6 (Python) · `dna/dna.py`

Levels: **Meets Expectations** · **Partially Meets Expectations** · **Does Not Meet Expectations**

## Specification summary

`python dna.py DATABASE.csv SEQUENCE.txt` — with the wrong number of command-line arguments, print an error message (any wording). Otherwise, load the CSV (header: `name`, then STR names) and the DNA sequence into memory; for each STR, find the longest run of consecutive repeats (the provided `longest_match` helper does this); print the name of the individual whose STR counts all match exactly, or `No match`.

Students may use `csv.reader` or `csv.DictReader`, lists or dicts, the provided helper or their own, and any control structure.

## Evidence kit

`test.csv`:

```
name,AGATC,AATG
Alice,2,1
Bob,3,2
Charlie,5,1
```

| Sequence | Expected | Diagnostic value |
|---|---|---|
| `AGATCAGATCAGATCTTAATGAATG` | `Bob` | ordinary match |
| `AGATCAGATCGGAATG` | `Alice` | ordinary match |
| `AGATCAGATCTTAGATCAGATCAGATCAATG` | `No match` | total-count logic gives `Charlie`; first-STR-only matching gives `Bob` |

Also test with a database having different STR columns (e.g., the distribution's small and large databases) and with 0, 1, and 3 arguments.

---

### Criterion A — Command-line argument validation

| Level | Evidence |
|---|---|
| **Meets Expectations** | 0, 1, or 3+ arguments → an error message is printed and the program stops without attempting to match. |
| **Partially Meets Expectations** | Error detected but handling is incomplete (prints message then continues and crashes; catches only some wrong counts; or exits silently without a message). |
| **Does Not Meet Expectations** | No validation; wrong argument counts produce a traceback or undefined behavior. |

*Feedback:* "Verify there are exactly two arguments after the program name and print an error otherwise."

### Criterion B — Loading the CSV database

| Level | Evidence |
|---|---|
| **Meets Expectations** | CSV from `sys.argv[1]` is read; STR names come from the header columns after `name`; works for databases with different STR sets. |
| **Partially Meets Expectations** | CSV read, but parsing is fragile (e.g., includes `name` as an STR, or fails for one layout). |
| **Does Not Meet Expectations** | STR names or file name hard-coded; database not read. |

*Feedback:* "Use the header row to discover which STRs to check."

### Criterion C — Loading the DNA sequence

| Level | Evidence |
|---|---|
| **Meets Expectations** | Full contents of the file from `sys.argv[2]` are read into a string. |
| **Partially Meets Expectations** | Read with a flaw affecting some inputs (partial read). |
| **Does Not Meet Expectations** | Not read, or a fixed file name used. |

*Feedback:* "Read the entire sequence file named on the command line."

### Criterion D — Longest consecutive STR runs

| Level | Evidence |
|---|---|
| **Meets Expectations** | Longest consecutive repeat count computed for every STR; the diagnostic sequence yields AGATC = 3, AATG = 1. |
| **Partially Meets Expectations** | Consecutive logic present with an edge-case error (run at end of sequence missed, off-by-one). |
| **Does Not Meet Expectations** | Total occurrences counted, wrong substring logic, or no computation. |

*Feedback:* "Count the longest unbroken streak of the STR, not every occurrence."

### Criterion E — Exact matching against individuals

| Level | Evidence |
|---|---|
| **Meets Expectations** | A person matches only when every STR count equals the computed one, with correct numeric comparison; all three diagnostic cases correct. |
| **Partially Meets Expectations** | Logic mostly right but a flow/type bug fails some cases (e.g., stops after first row, or prints both a name and `No match`). |
| **Does Not Meet Expectations** | Matches on any or only one STR, compares mismatched types so nothing matches, or no matching. |

*Feedback:* "Convert CSV values to `int` and require all STRs to agree."

### Criterion F — Result output

| Level | Evidence |
|---|---|
| **Meets Expectations** | Prints exactly the matching name, or exactly `No match`, once. |
| **Partially Meets Expectations** | Correct result with extra or altered text, or repeated output lines. |
| **Does Not Meet Expectations** | No result printed. |

*Feedback:* "Print the name alone, or `No match` exactly."

---

## Overall rating guide

- **Meets Expectations:** Criteria B–F at Meets; A at Meets or Partially Meets.
- **Partially Meets Expectations:** Program runs on valid input and prints a result; any criterion at Partially Meets, or one Does Not Meet outside D and E.
- **Does Not Meet Expectations:** Program fails on valid input, or D or E is at Does Not Meet.

Never lower a level because of reader choice, data structures, whether `longest_match` was reused, error-message wording, or program structure.
