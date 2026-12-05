# Cash — Level-Based Analytic Rubric

CS50x 2026, Problem Set 6 (Python) · `sentimental-cash/cash.py`

Each criterion is rated **Meets Expectations (ME)**, **Partially Meets Expectations (PME)**, or **Does Not Meet Expectations (DNME)**.

## Using the reference solution fairly

The supplied example (`get_float` with a `while amount < 0` loop, `round(amount * 100)`, then `divmod` over `(25, 10, 5, 1)`) is **one** valid solution. Submissions that subtract coins in `while` loops, use `//` and `%`, write helper functions per coin, use `Decimal`, or round in another correct way meet expectations if behavior matches the specification. Structure, naming, and prompt text are not evidence for any level.

## Inputs used to collect evidence

| Input | Expected final line |
|---|---|
| `0.41` | `4` |
| `0.15` | `2` |
| `1.6` | `7` |
| `23` | `92` |
| `4.2` | `18` |
| `0.29` | `5` |
| `4.35` | `18` |
| `0` | `0` |
| `-1` then `-2` then `0.41` | prompt repeats twice, then `4` |
| `foo` then `0.41` | prompt repeats, then `4` |

---

### Criterion 1 — Input via `get_float`, in dollars

| Level | Evidence |
|---|---|
| **ME** | `get_float` obtains the amount; dollars are interpreted correctly (`23` → $23.00). |
| **PME** | Alternate input method with correct dollar interpretation; non-numeric input may not be handled gracefully. |
| **DNME** | Amount treated as cents, hard-coded, or never read. |

Feedback: "Use `get_float` as the specification requires."

### Criterion 2 — Re-prompting until the amount is non-negative

| Level | Evidence |
|---|---|
| **ME** | Consecutive negative entries all trigger new prompts; `0` is accepted. |
| **PME** | Only one re-prompt, or `0` incorrectly treated as invalid. |
| **DNME** | Negatives processed as amounts, or program quits/errs instead of re-prompting. |

Feedback: "Repeat the prompt as long as the user enters a negative number."

### Criterion 3 — Exact conversion to cents

| Level | Evidence |
|---|---|
| **ME** | Correct results for `0.29` (5), `4.35` (18), `4.2` (18) and the other inputs. |
| **PME** | Truncation causes wrong answers only for imprecise float values (e.g., `0.29` → 4, `4.35` → 22). |
| **DNME** | Floating-point dollar arithmetic yields wrong answers for many inputs, or no conversion is attempted. |

Feedback: "Round `amount * 100` to the nearest integer before counting coins."

### Criterion 4 — Minimum coin count with the four denominations

| Level | Evidence |
|---|---|
| **ME** | Minimal count for every test input using 25¢, 10¢, 5¢, 1¢. |
| **PME** | Greedy idea present, but one coin type skipped or remainder mishandled for one denomination. |
| **DNME** | Counts generally not minimal, wrong denominations, or no computation. |

Feedback: "Use the largest coin possible at each step."

### Criterion 5 — Last line of output

| Level | Evidence |
|---|---|
| **ME** | Final line contains only the integer then a newline. |
| **PME** | Correct number but with extra text/decimal on the line, or followed by another line. |
| **DNME** | No count printed. |

Feedback: "Automated tests read only your last line—print just the integer."

### Criterion 6 — Runs as Python

| Level | Evidence |
|---|---|
| **ME** | `python cash.py` runs without errors for all inputs above. |
| **PME** | Requires a trivial fix (filename) or errors only after correct output. |
| **DNME** | Fails to run or crashes before producing output. |

Feedback: "Ensure the file runs with `python cash.py`."

---

## Summary rating

- **ME overall:** Criteria 2–5 at ME; criteria 1 and 6 at ME or PME.
- **PME overall:** Runs and prints a count; at least one criterion at PME or one DNME in criterion 1 or 3.
- **DNME overall:** Does not run, or criterion 4 is DNME.
