# Grading Rubric: CS50x Problem Set 6 — Sentimental Readability (Reference-Informed Points)

A 100-point analytic grading rubric for evaluating `readability.py`.

---

## Rubric Breakdown Summary

| Criterion | Max Points |
| :--- | :--- |
| 1. User Input Handling via CS50 `get_string` | 15 |
| 2. Text Parsing and Component Counting (Letters, Words, Sentences) | 35 |
| 3. Coleman-Liau Formula Computation and Rounding | 25 |
| 4. Grade Output Classification and Formatting | 25 |
| **Total** | **100** |

---

## Detailed Grading Criteria

### 1. User Input Handling via CS50 `get_string` (15 Points)
Evaluates whether the program requests and captures the text input using `get_string` from the `cs50` library.
- **Full Credit (15 pts)**: Imports and uses `get_string` from `cs50` to prompt the user. Correctly receives arbitrary text input including spaces and punctuation.
- **Partial Credit (5 pts)**: Solicits input using standard Python `input()` instead of `get_string`, but otherwise captures user text properly.
- **Zero Credit (0 pts)**: Fails to capture input, hardcodes input strings, or crashes when reading text.
- **Feedback Guidance**: Use `from cs50 import get_string` to obtain user input strings as required by the specification.

---

### 2. Text Parsing and Component Counting (35 Points)
Evaluates the accurate tallying of letters, words, and sentences across the input text.
- **Letters (10 pts)**: Counts all uppercase (`A-Z`) and lowercase (`a-z`) alphabetical characters while ignoring spaces, digits, and punctuation.
- **Words (15 pts)**: Correctly identifies sequences of characters separated by spaces (e.g., using `split()` or space counting).
- **Sentences (10 pts)**: Correctly identifies sentence boundaries by counting periods (`.`), exclamation points (`!`), and question marks (`?`).
- **Scoring Rules**:
  - Full Credit (35 pts): All three counts are accurate. Valid alternatives to the reference implementation (such as loops, list comprehensions, `isalpha()`, or regex) are fully credited.
  - Partial Credit (10–25 pts): Deduct 10 points for each miscounted or incorrectly identified component.
  - Zero Credit (0 pts): Fails to count text components or yields arbitrary values.
- **Feedback Guidance**: Ensure letter counting isolates `[a-zA-Z]`, word counting tracks space-separated tokens, and sentence counting registers each `.`, `!`, or `?`.

---

### 3. Coleman-Liau Formula Computation and Rounding (25 Points)
Evaluates the mathematical implementation of the Coleman-Liau index and proper rounding to the nearest integer.
- **Full Credit (25 pts)**: Accurately calculates $L$ (letters per 100 words) and $S$ (sentences per 100 words), computes $\text{index} = 0.0588 \times L - 0.296 \times S - 15.8$, and correctly rounds the result to the nearest integer using `round()`.
- **Partial Credit (10 pts)**:
  - Implements the formula but omits scaling per 100 words ($L$ and $S$ calculated directly from raw counts) (-15 pts).
  - OR uses truncation (`int()`) instead of nearest-integer rounding (`round()`), causing off-by-one errors on boundary values (-10 pts).
  - OR contains typographical errors in the formula coefficients (-15 pts).
- **Zero Credit (0 pts)**: Implements an invalid formula, divides by zero, or fails to compute the index.
- **Feedback Guidance**: Verify that $L = (letters / words) * 100$ and $S = (sentences / words) * 100$. Round the index using `round(index)` rather than `int()`.

---

### 4. Grade Output Classification and Formatting (25 Points)
Evaluates the formatting and conditional branch classification of the final calculated grade.
- **Full Credit (25 pts)**: Emits exact output matching the CS50 specification:
  - `"Before Grade 1"` when the rounded index is $< 1$.
  - `"Grade 16+"` when the rounded index is $\ge 16$.
  - `"Grade X"` where X is the integer grade level (from 1 to 15).
- **Partial Credit (10 pts)**:
  - Logic is correct but output string has casing/spacing defects (e.g., `"grade 1"`, `"Grade16+"`, `"Before grade 1"`) (-10 pts).
  - OR boundary conditions are slightly inverted (e.g., checking $\le 1$ instead of $< 1$, or $> 16$ instead of $\ge 16$) (-10 pts).
- **Zero Credit (0 pts)**: Prints only numbers without `"Grade"` labels, fails to implement boundary branches, or prints incorrect classifications.
- **Feedback Guidance**: Match the exact output strings: `"Before Grade 1"`, `"Grade 16+"`, and `"Grade {X}"` with matching capitalization and spacing.
