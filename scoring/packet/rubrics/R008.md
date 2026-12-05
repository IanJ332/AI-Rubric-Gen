# Grading Rubric: CS50x Problem Set 6 — Sentimental Readability (Reference-Informed Levels)

An analytic, level-based grading rubric for evaluating `readability.py`.

---

## Evaluation Criteria

### 1. CS50 Library Input Acquisition (`get_string`)
- **Meets Expectations**: Uses `get_string` from the `cs50` library to prompt for and obtain the input text. Correctly receives arbitrary text input including spaces, punctuation, and mixed capitalization.
- **Partially Meets Expectations**: Solicits user input using standard Python `input()` instead of `get_string`, but otherwise captures the string accurately.
- **Does Not Meet Expectations**: Hardcodes text, fails to capture user input, or throws unhandled exceptions when reading input.
- **Feedback Guidance**: Use `from cs50 import get_string` to prompt for text input as specified.

---

### 2. Text Parsing and Component Counting (Letters, Words, Sentences)
- **Meets Expectations**: Accurately counts letters, words, and sentences according to the specification. Any valid Python technique (e.g., character iteration, `isalpha()`, string comprehensions, `split()`, or regex) is fully credited:
  - **Letters**: Identifies any uppercase (`A-Z`) or lowercase (`a-z`) alphabetical character.
  - **Words**: Counts sequences of characters separated by spaces.
  - **Sentences**: Counts occurrences of sentence-terminating punctuation (`.`, `!`, `?`).
- **Partially Meets Expectations**: Correctly counts two of the three components, but miscalculates the third (e.g., including punctuation in letter counts, miscounting words due to whitespace quirks, or omitting `!` or `?` from sentence terminators).
- **Does Not Meet Expectations**: Fails to accurately count multiple components or produces arbitrary counts.
- **Feedback Guidance**: Ensure letter counting strictly isolates alphabetical characters (`[a-zA-Z]`), word counting tracks space-separated tokens, and sentence counting registers each `.`, `!`, or `?`.

---

### 3. Coleman-Liau Index Calculation & Rounding
- **Meets Expectations**: Correctly computes $L = \frac{\text{letters}}{\text{words}} \times 100$ and $S = \frac{\text{sentences}}{\text{words}} \times 100$, applies the formula $\text{index} = 0.0588 \times L - 0.296 \times S - 15.8$, and accurately rounds the result to the nearest integer using `round()`.
- **Partially Meets Expectations**: Implements the formula but omits scaling per 100 words, introduces minor typographical errors in constants, or uses truncation (`int()`) instead of nearest-integer rounding (`round()`).
- **Does Not Meet Expectations**: Uses an incorrect mathematical formulation, divides by incorrect variables, or fails to compute the index.
- **Feedback Guidance**: Check that $L$ and $S$ are properly scaled per 100 words ($100 \times \text{count} / \text{words}$) and round the final index using `round()`.

---

### 4. Output Classification and Formatting
- **Meets Expectations**: Formats and prints the final grade according to the specified thresholds:
  - Prints `"Before Grade 1"` when the rounded grade is $< 1$.
  - Prints `"Grade 16+"` when the rounded grade is $\ge 16$.
  - Prints `"Grade X"` (where X is the rounded integer) for grades 1 through 15.
  - Exact spelling, casing, and spacing are observed.
- **Partially Meets Expectations**: Correctly computes the grade but includes minor string formatting deviations (e.g., `"grade 16+"`, `"GradeX"`), or exhibits boundary threshold errors (e.g., checking $\le 1$ instead of $< 1$, or $> 16$ instead of $\ge 16$).
- **Does Not Meet Expectations**: Emits raw numeric scores without `"Grade"` labels or fails to handle boundary conditions.
- **Feedback Guidance**: Ensure exact string formatting: `"Before Grade 1"`, `"Grade 16+"`, and `"Grade {X}"` with matching spacing and capitalization.
