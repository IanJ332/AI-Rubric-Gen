# Cash — Level-Based Analytic Rubric

CS50x 2026 · Problem Set 6 (Python) · `sentimental-cash/cash.py`

Levels: **Meets Expectations** · **Partially Meets Expectations** · **Does Not Meet Expectations**

## What the specification requires

1. Read the change owed, in dollars, using `get_float` (e.g., `9.75` for $9.75; `9` or `9.00` for $9).
2. If the value is negative, re-prompt again and again until the user enters a non-negative amount.
3. Using only quarters (25¢), dimes (10¢), nickels (5¢), and pennies (1¢), compute the minimum number of coins.
4. The last line of output must be only that integer followed by a newline.

Any correct approach is acceptable (greedy loops, `//` and `%`, `divmod`, per-coin helpers, etc.). Graders should not require a particular rounding function, loop form, or program structure.

### Evidence-gathering inputs

`0.41`→`4` · `0.01`→`1` · `0.15`→`2` · `1.6`→`7` · `23`→`92` · `4.2`→`18` · `0.29`→`5` · `4.35`→`18` · `0`→`0` · `-1` then `0.41` → re-prompt then `4` · `foo` then `0.41` → re-prompt then `4`

---

### Criterion 1 — Reading the amount in dollars with `get_float`

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | `get_float` is used; dollar inputs such as `0.41` and `23` are interpreted as dollars. |
| **Partially Meets Expectations** | A different input method is used but dollars are interpreted correctly; non-numeric input may crash. |
| **Does Not Meet Expectations** | Input is interpreted as cents, not read at all, or hard-coded. |

*Feedback:* "The spec asks for `get_float`, with input in dollars."

### Criterion 2 — Re-prompting for negative amounts

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | Every negative entry produces another prompt, for any number of attempts; `0` is accepted and yields `0`. |
| **Partially Meets Expectations** | Re-prompts only once, or wrongly rejects `0`. |
| **Does Not Meet Expectations** | Negative values are accepted and processed, or the program exits instead of re-prompting. |

*Feedback:* "Loop until the amount is not negative."

### Criterion 3 — Converting dollars to an exact number of cents

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | Inputs with imprecise float representations (`0.29`, `4.35`, `4.2`) all give correct coin counts (`5`, `18`, `18`). |
| **Partially Meets Expectations** | Most inputs are correct, but some imprecise values are off (e.g., `0.29` → `4`, `4.35` → `22`) because cents are truncated rather than rounded. |
| **Does Not Meet Expectations** | Arithmetic on raw floats yields wrong answers for many ordinary inputs, or no cents conversion logic exists. |

*Feedback:* "Floating-point values like 0.29 are stored as 0.28999…; round before converting to an integer number of cents."

### Criterion 4 — Computing the minimum number of coins

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | All test inputs return the minimum coin count using exactly the four specified denominations. |
| **Partially Meets Expectations** | Approach is greedy but one denomination is missing or mishandled, giving wrong counts for a subset of inputs (e.g., `0.15` → `6` when nickels are skipped). |
| **Does Not Meet Expectations** | Counts are not minimal for most inputs, wrong denominations are used, or no computation is performed. |

*Feedback:* "Take as many quarters as possible, then dimes, then nickels, then pennies."

### Criterion 5 — Output format of the final line

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | The final line of output is exactly the integer and a newline (e.g., `4`). |
| **Partially Meets Expectations** | Correct number, but the final line contains extra text or formatting (e.g., `4.0`, `Coins: 4`), or the number is followed by another output line. |
| **Does Not Meet Expectations** | No coin count is printed. |

*Feedback:* "Print only the integer as your last line of output."

### Criterion 6 — Executable Python solution

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | `python cash.py` runs to completion without errors; correct file name. |
| **Partially Meets Expectations** | Runs after a trivial fix (renaming file) or errors only after printing the correct answer. |
| **Does Not Meet Expectations** | Does not run (syntax error, crash before output, not Python). |

*Feedback:* "Check your imports and file name so the program runs as `python cash.py`."

---

## Overall determination

- **Meets Expectations:** Criteria 2–5 at Meets; 1 and 6 at Meets or Partially Meets.
- **Partially Meets Expectations:** Program runs and outputs a coin count; one or more criteria at Partially Meets, or a single Does Not Meet in criterion 1 or 3.
- **Does Not Meet Expectations:** Program does not run, or criterion 4 is at Does Not Meet.

Never lower a level for algorithm style, helper usage, variable names, prompt text, or for not validating the textual "money format" of input (explicitly unnecessary per the spec).
