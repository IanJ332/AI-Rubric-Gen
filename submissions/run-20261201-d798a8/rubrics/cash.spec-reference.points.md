# Cash — Point-Based Grading Rubric (100 points)

CS50x 2026 · Problem Set 6 (Python) · `sentimental-cash/cash.py`

## Grader notes

- **Source of requirements:** the official specification only. The example reference solution (re-prompt with `while amount < 0`, convert with `round(amount * 100)`, loop over `(25, 10, 5, 1)` with `divmod`) is **one** valid implementation. Equivalent approaches—`while` loops that subtract coins, `//` and `%`, separate per-coin functions, `int(amount * 100 + 0.5)`, `Decimal`, or any method that produces the correct integer cents—earn full credit.
- Prompt wording and any lines printed before the final line are not graded.
- Do not penalize the same underlying bug in more than one criterion.

## Test inputs and expected final line

| Input | Expected |
|---|---|
| `0.41` | `4` |
| `0.01` | `1` |
| `0.15` | `2` |
| `1.6` | `7` |
| `23` | `92` |
| `4.2` | `18` |
| `0.29` | `5` |
| `4.35` | `18` |
| `0` | `0` |
| `-1`, `-0.5`, then `0.41` | two re-prompts, then `4` |
| `foo`, then `0.41` | re-prompt, then `4` |

---

### 1. Amount read with `get_float`, interpreted as dollars — 10 pts

- **10:** `get_float` used; `9.75` means $9.75 and `9` means $9.00.
- **5–7:** Different input mechanism with correct dollar interpretation (7 if non-numeric input is still handled without crashing, 5 if it crashes).
- **2–4:** Unit misinterpreted (treats input as cents).
- **0:** No input / hard-coded amount.
- *Feedback:* "Use `get_float`; input is dollars without the `$` sign."

### 2. Non-negative validation with repeated re-prompt — 15 pts

- **15:** Every negative input re-prompts until a non-negative value arrives; `0` accepted.
- **8–11:** Only one re-prompt, or `0` incorrectly rejected.
- **3–6:** Detects negative but exits/prints error instead of re-prompting.
- **0:** No validation.
- *Feedback:* "Keep prompting while the value is below zero."

### 3. Correct integer cents despite floating-point imprecision — 20 pts

- **20:** `0.29`, `4.35`, `4.2`, and all other test inputs produce correct counts.
- **10–14:** Truncation error on imprecise values (e.g., `int(amount * 100)` gives `0.29` → `4`, `4.35` → `22`) while other inputs are correct.
- **3–8:** Works on raw float dollars (e.g., subtracting `0.25`, `0.10`), producing wrong answers on several common inputs.
- **0:** No workable conversion.
- *Feedback:* "Round to the nearest cent—`0.29 * 100` evaluates to `28.999…`."

### 4. Minimum coins with 25¢/10¢/5¢/1¢ — 30 pts

- **30:** Minimum count for all inputs; exactly the four specified denominations.
- **20–25:** One denomination omitted or mishandled (e.g., `0.15` → `6` without nickels).
- **10–19:** Non-minimal counts for multiple inputs, or incorrect denominations.
- **1–9:** Attempted, but wrong for most inputs.
- **0:** No coin computation.
- *Feedback:* "Process coins from largest to smallest, carrying the remainder to the next coin."

### 5. Final output line is just the integer — 15 pts

- **15:** Last line is solely the integer plus newline.
- **8:** Correct value with extra text/format on the line (`Coins: 4`, `4.0`).
- **3:** Correct value printed, but not on the last line.
- **0:** Count not printed.
- *Feedback:* "The last line must be only the number (no label, no decimal)."

### 6. Runs as a Python program — 10 pts

- **10:** `python cash.py` runs without errors; correct file name and folder.
- **5–7:** Misnamed file/folder, or error raised after correct output.
- **0:** Does not run.
- *Feedback:* "Confirm your import of `get_float` and the file name."

---

| Criterion | Max |
|---|---|
| 1. `get_float` dollar input | 10 |
| 2. Negative re-prompt | 15 |
| 3. Cents conversion | 20 |
| 4. Minimum coins | 30 |
| 5. Final-line format | 15 |
| 6. Runs in Python | 10 |
| **Total** | **100** |

**Never deduct for:** not matching the reference's structure (`divmod`, tuple loop, `main()`), variable names, prompt text, or lack of input-format checking (the specification says formatting need not be checked).
