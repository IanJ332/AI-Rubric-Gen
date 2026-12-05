# Readability — Level-Based Analytic Rubric

CS50x 2026 · Problem Set 6 (Python) · `sentimental-readability/readability.py`

Levels per criterion: **Meets Expectations** · **Partially Meets Expectations** · **Does Not Meet Expectations**

## Specification summary

The program reads text with `get_string`, counts letters (A–Z, a–z only), words (character sequences separated by spaces), and sentences (each `.`, `!`, `?`), computes the Coleman-Liau index `0.0588 * L - 0.296 * S - 15.8` (L and S are letters and sentences per 100 words), and prints `Grade X` (X rounded to nearest integer), `Grade 16+` (index ≥ 16), or `Before Grade 1` (index < 1).

Any counting technique (loops, generator expressions, regular expressions, `split()`, character comparisons) and any program structure are acceptable.

## Evidence texts

| Text | Expected |
|---|---|
| `The cat sat. The dog ran. We hid.` | `Before Grade 1` |
| `I like to play outside with my friends. We run, jump, and laugh until dinner time.` | `Grade 4` (63 letters, 16 words, 2 sentences) |
| `My brother likes to read books about space and stars. He wants to visit the moon someday, and he practices drawing rockets every afternoon.` | `Grade 9` (113 letters, 24 words, 2 sentences) |
| `Comprehensive environmental regulations, implemented incrementally across numerous jurisdictions, fundamentally transformed industrial manufacturing methodologies throughout the twentieth century.` | `Grade 16+` |

---

### Criterion A — Input with `get_string`, output with `print`

| Level | Evidence |
|---|---|
| **Meets Expectations** | Text read via `get_string`; result printed via `print`. |
| **Partially Meets Expectations** | A different input function is used, but the program otherwise works. |
| **Does Not Meet Expectations** | Text is hard-coded or nothing is printed. |

*Feedback:* "Use `get_string` as the spec directs."

### Criterion B — Counting letters

| Level | Evidence |
|---|---|
| **Meets Expectations** | Only uppercase and lowercase English letters are counted; punctuation, digits, apostrophes, and spaces are not. |
| **Partially Meets Expectations** | Letters counted, but some non-letters are included or one case is omitted; punctuated texts give shifted grades (e.g., `Grade 5` instead of `Grade 4`). |
| **Does Not Meet Expectations** | No letter count, or all characters counted indiscriminately. |

*Feedback:* "Count only A–Z and a–z."

### Criterion C — Counting words

| Level | Evidence |
|---|---|
| **Meets Expectations** | Word counts equal the number of space-separated sequences (16 and 24 for the middle texts). |
| **Partially Meets Expectations** | Systematic off-by-one (e.g., counts spaces only). |
| **Does Not Meet Expectations** | Word definition contradicts the spec (e.g., splits on punctuation), or no count. |

*Feedback:* "Words are separated by spaces; don't forget the last word."

### Criterion D — Counting sentences

| Level | Evidence |
|---|---|
| **Meets Expectations** | Each `.`, `!`, and `?` counted. |
| **Partially Meets Expectations** | One of the three punctuation marks is not counted. |
| **Does Not Meet Expectations** | Sentences determined by an unrelated rule, or no count. |

*Feedback:* "Treat `.`, `!`, and `?` as sentence endings."

### Criterion E — Computing the Coleman-Liau index

| Level | Evidence |
|---|---|
| **Meets Expectations** | Correct formula; L and S computed as per-100-word averages with floating-point division. |
| **Partially Meets Expectations** | Formula present but with an arithmetic flaw such as integer division or premature truncation that changes some grades. |
| **Does Not Meet Expectations** | L or S not scaled per 100 words, wrong coefficients/signs, or formula missing. |

*Feedback:* "L = letters / words × 100 and S = sentences / words × 100."

### Criterion F — Rounding and printing `Grade X`

| Level | Evidence |
|---|---|
| **Meets Expectations** | Prints exactly `Grade X` with X rounded to the nearest integer (3.65 → 4; 9.42 → 9). Tie-breaking at exactly .5 is not judged. |
| **Partially Meets Expectations** | Truncates instead of rounding, or label formatting differs slightly (`Grade: 4`, `Grade 4.0`). |
| **Does Not Meet Expectations** | Grade not printed in recognizable `Grade X` form. |

*Feedback:* "Round to the nearest integer, then print `Grade X`."

### Criterion G — Out-of-range outputs

| Level | Evidence |
|---|---|
| **Meets Expectations** | Index ≥ 16 → `Grade 16+`; index < 1 → `Before Grade 1`, text exact. Comparing either the raw or rounded index is acceptable (the spec does not distinguish the narrow bands [0.5, 1) and [15.5, 16)). |
| **Partially Meets Expectations** | Only one of the two boundary outputs is correct, or text is slightly off. |
| **Does Not Meet Expectations** | Neither boundary handled (e.g., prints `Grade 44` or `Grade -10`). |

*Feedback:* "Add checks for indices of 16 or more and below 1."

---

## Overall rating guide

- **Meets Expectations:** All criteria B–G at Meets; A at Meets or Partially Meets.
- **Partially Meets Expectations:** Program runs and prints a grade label; any criterion at Partially Meets, or one at Does Not Meet among B–G.
- **Does Not Meet Expectations:** Program does not run, or two or more of B–G are at Does Not Meet.

No level may be lowered for structure, helper functions, counting approach, or naming choices the specification does not mandate.
