# Readability — Level-Based Analytic Rubric

CS50x 2026 · Problem Set 6 (Python) · `sentimental-readability/readability.py`

Levels: **Meets Expectations (ME)** · **Partially Meets Expectations (PME)** · **Does Not Meet Expectations (DNME)**

## Notes on the reference implementation

The example solution counts with generator expressions, uses `len(text.split())` for words, applies `round()`, and checks `grade < 1` / `grade >= 16`. It is **one** valid implementation. Explicit loops, regular expressions, ASCII-restricted `isalpha()`, space counting, separate helper functions, and other correct designs meet expectations equally. Comparing the raw index instead of the rounded grade to the thresholds is also acceptable; the specification's wording permits either, and they differ only in the narrow bands [0.5, 1) and [15.5, 16).

## Evidence inputs

| Text | Expected |
|---|---|
| `The cat sat. The dog ran. We hid.` | `Before Grade 1` |
| `I like to play outside with my friends. We run, jump, and laugh until dinner time.` | `Grade 4` |
| `My brother likes to read books about space and stars. He wants to visit the moon someday, and he practices drawing rockets every afternoon.` | `Grade 9` |
| `Comprehensive environmental regulations, implemented incrementally across numerous jurisdictions, fundamentally transformed industrial manufacturing methodologies throughout the twentieth century.` | `Grade 16+` |

---

### 1. Input/output functions

| Level | Evidence |
|---|---|
| **ME** | `get_string` reads the text; `print` writes the result. |
| **PME** | Different input function; otherwise works. |
| **DNME** | Hard-coded text or no output. |

Feedback: "Read the text with `get_string`."

### 2. Letter counting

| Level | Evidence |
|---|---|
| **ME** | Counts only A–Z/a–z (63 letters in the `Grade 4` text; 113 in the `Grade 9` text). |
| **PME** | Includes some non-letters or omits one case; punctuated texts shift by a grade. |
| **DNME** | No letter count or counts every character. |

Feedback: "Commas, periods, and apostrophes are not letters."

### 3. Word counting

| Level | Evidence |
|---|---|
| **ME** | Space-separated sequences counted (16 and 24 words in the middle texts). |
| **PME** | Consistently off by one. |
| **DNME** | Rule contradicts spec or no count. |

Feedback: "Remember the final word after the last space."

### 4. Sentence counting

| Level | Evidence |
|---|---|
| **ME** | Every `.`, `!`, `?` counted. |
| **PME** | One terminator type missing. |
| **DNME** | Unrelated rule or no count. |

Feedback: "Include `!` and `?`, not only periods."

### 5. Index calculation

| Level | Evidence |
|---|---|
| **ME** | `0.0588 * L - 0.296 * S - 15.8` with L, S as per-100-word float averages. |
| **PME** | Correct formula with integer division or premature truncation affecting some outputs. |
| **DNME** | Missing scaling, wrong coefficients, or no formula. |

Feedback: "Scale letters and sentences to per-100-word averages."

### 6. Rounded `Grade X` output

| Level | Evidence |
|---|---|
| **ME** | Exact `Grade X` with nearest-integer X (3.65 → 4, 9.42 → 9); exact-.5 ties not judged. |
| **PME** | Truncates, or minor label deviation (`Grade 4.0`, `Grade: 4`). |
| **DNME** | No recognizable `Grade X` output. |

Feedback: "Use rounding, not truncation."

### 7. Boundary outputs

| Level | Evidence |
|---|---|
| **ME** | `Grade 16+` for index ≥ 16 and `Before Grade 1` for index < 1, exact text. |
| **PME** | One boundary correct, or text slightly wrong. |
| **DNME** | No boundary handling (`Grade 44`, `Grade -10`). |

Feedback: "Handle both extremes with the exact strings from the spec."

---

## Summary rating

- **ME:** Criteria 2–7 all ME; criterion 1 ME or PME.
- **PME:** Runs and prints a grade label; at least one PME, or a single DNME among 2–7.
- **DNME:** Does not run, or two or more of 2–7 at DNME.

Divergence from the reference's structure or technique is never evidence for a lower level.
