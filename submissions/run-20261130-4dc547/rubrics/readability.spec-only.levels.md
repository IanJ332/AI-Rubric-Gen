# Grading Rubric: CS50x Problem Set 6 — Sentimental Readability (Levels)

An analytic, level-based grading rubric for evaluating `readability.py`.

---

## Evaluation Criteria

### 1. User Input Handling via CS50 `get_string`
- **Meets Expectations**: Uses `get_string` from the `cs50` library to prompt for and read input text from the user. Accurately handles sentences containing spaces, punctuation, and mixed casing.
- **Partially Meets Expectations**: Collects user input using standard Python `input()` instead of `get_string`, but otherwise processes the string properly.
- **Does Not Meet Expectations**: Hardcodes text, fails to capture user input, or crashes when reading strings.
- **Feedback Guidance**: Use `from cs50 import get_string` to obtain user input strings as required by the CS50 specification.

---

### 2. Text Parsing and Component Counting (Letters, Words, Sentences)
- **Meets Expectations**: Correctly counts letters, words, and sentences according to the specification:
  - **Letters**: Identifies any uppercase (`A-Z`) or lowercase (`a-z`) alphabetical character (ignoring numbers, spaces, and punctuation).
  - **Words**: Counts any sequence of characters separated by spaces (e.g., using `split()` or space counting).
  - **Sentences**: Counts every occurrence of a period (`.`), exclamation point (`!`), or question mark (`?`) as the end of a sentence.
- **Partially Meets Expectations**: Correctly counts two of the three components, but miscalculates the third (e.g., counts punctuation or digits as letters, miscounts words due to consecutive spaces, or fails to count `!` or `?` as sentence terminators).
- **Does Not Meet Expectations**: Miscalculates multiple text components or fails to parse the string, resulting in inaccurate counts.
- **Feedback Guidance**: Ensure letters include only `[a-zA-Z]`, words are determined by space-separated sequences, and sentences are incremented by each `.`, `!`, or `?`.

---

### 3. Coleman-Liau Formula Application
- **Meets Expectations**: Correctly computes $L = \frac{\text{letters}}{\text{words}} \times 100$ and $S = \frac{\text{sentences}}{\text{words}} \times 100$, and accurately applies the formula:
  $$\text{index} = 0.0588 \times L - 0.296 \times S - 15.8$$
  Rounds the resulting index to the nearest integer.
- **Partially Meets Expectations**: Computes $L$ and $S$ but introduces arithmetic errors in the constants, forgets to scale $L$ and $S$ per 100 words, or uses truncation instead of proper rounding (e.g., `int()` instead of `round()`).
- **Does Not Meet Expectations**: Uses an incorrect formula, divides by letters/sentences instead of words, or fails to compute the index.
- **Feedback Guidance**: Verify that $L$ and $S$ represent averages per 100 words ($100 \times \text{count} / \text{words}$) and that the formula result is rounded to the nearest integer using `round()`.

---

### 4. Output Formatting and Grade Classification
- **Meets Expectations**: Correctly classifies and formats the grade level according to the specified thresholds:
  - Prints `"Before Grade 1"` if the computed index is less than 1.
  - Prints `"Grade 16+"` if the computed index is 16 or higher.
  - Prints `"Grade X"` (where X is the rounded integer) for grades 1 through 15.
  - Output matches exact spelling, casing, and spacing.
- **Partially Meets Expectations**: Calculates the grade correctly but contains minor formatting errors (e.g., lowercase `"grade 16+"`, missing space in `"GradeX"`), or misapplies boundary conditions (e.g., checking $\le 1$ instead of $< 1$, or $> 16$ instead of $\ge 16$).
- **Does Not Meet Expectations**: Outputs only raw numeric scores without labels, or fails to implement the `"Before Grade 1"` and `"Grade 16+"` boundary conditions.
- **Feedback Guidance**: Check your boundary conditions: use `"Before Grade 1"` for values $< 1$, `"Grade 16+"` for values $\ge 16$, and `"Grade {X}"` for values from 1 to 15. Ensure exact casing and spacing.
