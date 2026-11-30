# Grading Rubric: CS50x Problem Set 6 — Sentimental Mario (More) (Levels)

An analytic, level-based grading rubric for evaluating `mario.py`.

---

## Evaluation Criteria

### 1. CS50 Library Input Acquisition (`get_int`)
- **Meets Expectations**: Uses `get_int` from the `cs50` library to prompt the user for the half-pyramid's height. Correctly captures integer values entered at the terminal.
- **Partially Meets Expectations**: Solicits input using standard Python `input()` and manually casts with `int()`, or introduces custom error handling that behaves inconsistently with `get_int`.
- **Does Not Meet Expectations**: Fails to prompt for input, hardcodes the height value, or throws unhandled exceptions on invalid input formats.
- **Feedback Guidance**: Import and utilize `get_int` from `cs50` to prompt the user and handle integer inputs robustly.

---

### 2. Input Validation and Range Enforcement (1 to 8 Inclusive)
- **Meets Expectations**: Continually re-prompts the user whenever the input is not a positive integer between 1 and 8 inclusive. Successfully rejects negative numbers (e.g., `-1`), zero (`0`), integers greater than 8 (e.g., `9`), non-numeric strings (e.g., `foo`), and empty inputs until a value in $[1, 8]$ is provided.
- **Partially Meets Expectations**: Re-prompts once but fails to loop continuously on invalid input, or has an off-by-one boundary error in the validation check (e.g., accepting `0` or `9`, or rejecting `1` or `8`).
- **Does Not Meet Expectations**: Accepts values outside the $[1, 8]$ range without re-prompting, or enters an infinite loop on valid inputs.
- **Feedback Guidance**: Ensure your input loop continuously re-prompts as long as `height < 1 or height > 8`. Both 1 and 8 must be accepted as valid.

---

### 3. Half-Pyramid Structure and Height/Width Progression
- **Meets Expectations**: Generates a double half-pyramid corresponding precisely to the user's input height using loops and `print`. For a height $h$, outputs exactly $h$ rows where row $i$ (from 1 to $h$) contains $i$ hashes on the left and $i$ hashes on the right.
- **Partially Meets Expectations**: Outputs half-pyramids with incorrect total rows (e.g., $h-1$ or $h+1$ rows), or exhibits an incorrect progression of hashes across rows.
- **Does Not Meet Expectations**: Does not use loops to construct the pyramid, outputs empty lines, or generates static/hardcoded shapes.
- **Feedback Guidance**: Use a loop iterating through row numbers from 1 up to `height` to dynamically scale the number of `#` characters printed on each row.

---

### 4. Alignment, Gap Sizing, and Trailing Whitespace
- **Meets Expectations**: Perfectly aligns the bottom-left corner with the left terminal margin by printing exactly $(h - i)$ leading spaces on row $i$. Separates the left and right half-pyramids with a gap of exactly two spaces (`"  "`), and leaves no additional spaces after the rightmost hash on each line.
- **Partially Meets Expectations**: Aligns the pyramid and creates the two-space gap, but leaves trailing spaces after the right pyramid hashes, or produces an inconsistent gap size (e.g., 1 space or 3 spaces).
- **Does Not Meet Expectations**: Fails to right-align the left half-pyramid (missing leading spaces), omits the two-space gap between pyramids, or severely misaligns the structure.
- **Feedback Guidance**: Verify each row is composed of `(height - row) * " "` + `row * "#"` + `"  "` + `row * "#"`. Check that no spaces are appended after the final hashes before the newline.
