# Grading Rubric — CS50x 2026 Problem Set 6: Cash (Python)

**Format:** Point-based analytic rubric · **Total:** 100 points
**Submission:** `cash.py` in `sentimental-cash/`

## Grading principles

- Requirements are taken only from the specification: get the amount in dollars with `get_float`; re-prompt until the value is non-negative; compute the minimum number of coins using quarters (25¢), dimes (10¢), nickels (5¢), and pennies (1¢); make the last line of output only that integer followed by a newline.
- Any correct algorithm is acceptable: greedy loops with subtraction, integer division with modulo, `divmod`, a loop over a tuple of denominations, separate helper functions per coin, or a single expression. Converting to cents with `round()` or any other method that yields the correct integer cents is acceptable.
- Prompt text and any output before the final line are not graded, provided the final line is only the integer.

## Suggested test cases

| Input | Expected final line | Purpose |
|---|---|---|
| `0.41` | `4` | basic greedy (25+10+5+1) |
| `0.01` | `1` | pennies |
| `0.15` | `2` | dime + nickel |
| `1.6` | `7` | dollars and cents |
| `23` | `92` | whole-dollar input without decimal |
| `4.2` | `18` | floating-point representation |
| `0.29` | `5` | `0.29 * 100` is slightly below 29; truncation yields 4 |
| `4.35` | `18` | `4.35 * 100` is slightly below 435; truncation yields 22 |
| `0` | `0` | zero is non-negative and valid |
| `-1`, then `0.41` | re-prompt, then `4` | negative rejection |
| `foo`, then `0.41` | re-prompt, then `4` | non-numeric input (handled by `get_float`) |

---

## Criterion 1 — Input via `get_float` in dollars (10 points)

| Credit | Evidence |
|---|---|
| **10** | Uses `get_float` from the CS50 library; interprets input as dollars (e.g., `9.75` means $9.75; `9` means $9.00). |
| **5–7** | Uses another input method (e.g., `float(input())`) but correctly interprets dollars and does not crash on non-numeric input. Award the lower end if non-numeric input crashes the program. |
| **2–4** | Input is treated as cents (e.g., expects `975`) or otherwise misinterprets the unit. |
| **0** | No input read; amount hard-coded. |

*Feedback:* "Use `get_float` as required; input is in dollars, so `0.41` means 41 cents."

## Criterion 2 — Re-prompting on negative input (15 points)

| Credit | Evidence |
|---|---|
| **15** | Any negative value (e.g., `-1`, `-0.01`) triggers a new prompt, repeatedly until a non-negative value is given; `0` is accepted. |
| **8–11** | Negatives are re-prompted only once, or `0` is wrongly rejected. |
| **3–6** | Negative input is detected but the program exits or prints an error instead of re-prompting. |
| **0** | No check; negative values are processed. |

*Feedback:* "Keep asking while the amount is negative; zero is a valid amount."

## Criterion 3 — Accurate conversion from dollars to whole cents (20 points)

Floating-point imprecision means `amount * 100` may not be an exact integer.

| Credit | Evidence |
|---|---|
| **20** | All test inputs, including `0.29`, `4.35`, and `4.2`, produce correct results; cents are computed via rounding or another method that yields the exact integer number of cents. |
| **10–14** | Works for most inputs but fails on values whose float representation falls just below the intended cent value (e.g., `0.29` → `4`, `4.35` → `22`) due to truncation (`int()`/`//` without rounding). |
| **3–8** | Computes directly with floating-point dollars (e.g., repeatedly subtracting `0.25`) such that several common inputs give wrong counts. |
| **0** | No meaningful conversion; results wrong for most inputs. |

*Feedback:* "`0.29 * 100` is `28.999…`; round to the nearest cent before converting to an integer."

## Criterion 4 — Minimum coin count using 25¢, 10¢, 5¢, 1¢ (30 points)

| Credit | Evidence |
|---|---|
| **30** | Correct minimum count for every test case; all four (and only these four) denominations are used. |
| **20–25** | Algorithm correct in structure but one denomination mishandled (e.g., nickels omitted so `0.15` → `6`, or a remainder not carried forward correctly for one coin). |
| **10–19** | Counts coins but not the minimum in multiple cases (e.g., uses only pennies past a point, or uses incorrect denominations such as 50¢). |
| **1–9** | Some coin arithmetic present but output is wrong for most inputs. |
| **0** | No coin computation. |

*Feedback:* "Use as many of the largest coin as possible, then move to the next smaller coin with what remains."

## Criterion 5 — Final output line is only the integer (15 points)

| Credit | Evidence |
|---|---|
| **15** | The program's last line of output consists solely of the integer count followed by a newline (e.g., `4`). |
| **8** | Integer is correct but formatted with extra characters on that line (e.g., `Coins: 4`, `4.0`, or trailing text). |
| **3** | Correct value printed but not as the final line (e.g., followed by another message). |
| **0** | No count printed. |

*Feedback:* "Print only the number on the last line so automated tests can read it—no labels and no decimal point."

## Criterion 6 — Working Python program (10 points)

| Credit | Evidence |
|---|---|
| **10** | `python cash.py` runs without errors for all valid inputs; written in Python; correct file name/location. |
| **5–7** | Minor packaging issue (wrong file or folder name) or an error that occurs only after the correct output. |
| **0** | Fails to run (syntax error, missing import causing crash, not Python). |

*Feedback:* "Make sure `from cs50 import get_float` is present and the file is named `cash.py`."

---

## Score summary

| Criterion | Points |
|---|---|
| 1. Input with `get_float` (dollars) | 10 |
| 2. Negative-input re-prompt | 15 |
| 3. Dollars → cents accuracy | 20 |
| 4. Minimum coin computation | 30 |
| 5. Final-line output format | 15 |
| 6. Working Python program | 10 |
| **Total** | **100** |

**Do not deduct for:** algorithm style (loops vs. division/modulo vs. `divmod`), use of helper functions, variable names, prompt wording, or not validating money "formatting" (the spec says this is unnecessary).
