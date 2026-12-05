# Readability — Point-Based Grading Rubric (100 points)

CS50x 2026, Problem Set 6 (Python) · `sentimental-readability/readability.py`

## Grader notes

- Grade against the official specification. The example reference implementation (generator-expression counts with `'a' <= char <= 'z' or 'A' <= char <= 'Z'`, `len(text.split())`, `char in '.!?'`, then `round(index)` with `< 1` / `>= 16` checks) is **one** valid approach. Loops, `isalpha()` with an ASCII check, regular expressions, counting spaces + 1, helper functions (`count_letters`, etc.), and alternative but correct rounding are all acceptable.
- The reference compares the *rounded* grade to the thresholds. The specification refers to the "index number"; comparing the raw index is also acceptable. These only differ for indices in [0.5, 1) and [15.5, 16), and neither reading is penalized.
- Avoid double deductions for one root cause.

## Test texts

| Text | L / W / S | Index | Expected |
|---|---|---|---|
| `The cat sat. The dog ran. We hid.` | 23 / 8 / 3 | −10.0 | `Before Grade 1` |
| `I like to play outside with my friends. We run, jump, and laugh until dinner time.` | 63 / 16 / 2 | 3.65 | `Grade 4` |
| `My brother likes to read books about space and stars. He wants to visit the moon someday, and he practices drawing rockets every afternoon.` | 113 / 24 / 2 | 9.42 | `Grade 9` |
| `Comprehensive environmental regulations, implemented incrementally across numerous jurisdictions, fundamentally transformed industrial manufacturing methodologies throughout the twentieth century.` | 177 / 17 / 1 | 43.7 | `Grade 16+` |

---

### 1. `get_string` input and `print` output — 5 pts
- **5:** `get_string` reads the text; `print` displays the result.
- **2–3:** Other input function, otherwise functional.
- **0:** Hard-coded text or no output.
- *Feedback:* "The spec asks you to use `get_string`."

### 2. Letters (A–Z, a–z only) — 15 pts
- **15:** Exactly alphabetic English letters counted; punctuation, apostrophes, digits, spaces excluded.
- **8–11:** Some non-letters included (e.g., punctuation), causing shifted grades (the `Grade 4` text becomes `Grade 5`).
- **3–6:** Only one case counted, or every non-space character counted.
- **0:** Not counted.
- *Feedback:* "Exclude punctuation from your letter count."

### 3. Words (space-separated sequences) — 15 pts
- **15:** Counts match the table (8, 16, 24, 17).
- **8–11:** Consistent off-by-one (spaces without + 1).
- **3–6:** Word rule contradicts the spec (splitting on punctuation, etc.).
- **0:** Not counted.
- *Feedback:* "Every space separates two words."

### 4. Sentences (`.`, `!`, `?`) — 15 pts
- **15:** All three terminators counted at every occurrence.
- **8–11:** One terminator ignored.
- **3–6:** Unrelated sentence rule.
- **0:** Not counted.
- *Feedback:* "Count each `.`, `!`, and `?`."

### 5. Coleman-Liau index — 20 pts
- **20:** `0.0588 * L - 0.296 * S - 15.8` with L and S as per-100-word floating-point averages.
- **12–15:** Integer division or early truncation causes some incorrect grades.
- **5–10:** Missing per-100 scaling or wrong coefficient/sign.
- **0:** Formula absent.
- *Feedback:* "Compute L and S as averages per 100 words using `/`, not `//`."

### 6. Rounding and `Grade X` text — 15 pts
- **15:** Prints `Grade X`, X = nearest integer, for indices in the normal range (3.65 → `Grade 4`; 9.42 → `Grade 9`). Exact-.5 tie handling is not penalized.
- **8–11:** Truncation instead of rounding, or slight label deviation (`Grade: 4`, `Grade 4.0`).
- **0–5:** Bare number or unrecognizable output.
- *Feedback:* "Round to the nearest integer and print in the form `Grade X`."

### 7. `Grade 16+` and `Before Grade 1` — 15 pts
- **15:** Both exact strings produced at the right thresholds (≥ 16; < 1), raw or rounded comparison accepted.
- **8–10:** Only one boundary handled correctly.
- **3–5:** Wrong text or clearly wrong threshold (e.g., `> 16` on the rounded grade, yielding `Grade 16`).
- **0:** No boundary handling.
- *Feedback:* "Print `Grade 16+` for 16 and above and `Before Grade 1` for below 1."

---

| Criterion | Max |
|---|---|
| 1. I/O mechanics | 5 |
| 2. Letters | 15 |
| 3. Words | 15 |
| 4. Sentences | 15 |
| 5. Index formula | 20 |
| 6. Rounding / `Grade X` | 15 |
| 7. Boundary outputs | 15 |
| **Total** | **100** |

If the program fails to run, award at most half credit on criteria whose logic is clearly present in the code. Never deduct for differing from the reference's structure, technique, or naming.
