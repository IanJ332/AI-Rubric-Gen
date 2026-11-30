# Grading Rubric: CS50x Problem Set 6 — Sentimental Mario (More) (Reference-Informed Levels)

An analytic, level-based grading rubric for evaluating `mario.py`.

---

## Evaluation Criteria

### 1. CS50 Library Input Gathering (`get_int`)
- **Meets Expectations**: Uses `get_int` from the `cs50` library to prompt the user and obtain the pyramid's height. Correctly handles integer inputs entered at the terminal.
- **Partially Meets Expectations**: Solicits input using standard Python `input()` and converts it manually via `int()`, or introduces custom error handling that diverges from standard `get_int` behavior.
- **Does Not Meet Expectations**: Fails to prompt for input, hardcodes the height value, or throws unhandled exceptions when reading input.
- **Feedback Guidance**: Use `from cs50 import get_int` to prompt the user for the half-pyramid height.

---

### 2. Height Validation and Range Enforcement ($1 \le h \le 8$)
- **Meets Expectations**: Enforces that height is a positive integer between 1 and 8, inclusive. Continuously re-prompts the user whenever input is $< 1$ (e.g., `-1`, `0`), $> 8$ (e.g., `9`), non-numeric (e.g., `foo`), or empty. Accurately accepts boundaries `1` and `8` without re-prompting.
- **Partially Meets Expectations**: Re-prompts once but terminates without continuous looping, or has boundary check errors (e.g., rejecting `1` or `8`, or accepting `0` or `9`).
- **Does Not Meet Expectations**: Accepts invalid heights without re-prompting, or enters an infinite loop when given a valid integer in $[1, 8]$.
- **Feedback Guidance**: Ensure your validation loop condition continues prompting while `height < 1 or height > 8`. Both 1 and 8 are valid inputs.

---

### 3. Double Half-Pyramid Structure and Row Progression
- **Meets Expectations**: Generates a double half-pyramid with exactly $h$ rows. For row $i$ (from 1 to $h$), outputs $i$ hashes for the left half-pyramid and $i$ hashes for the right half-pyramid. Any valid loop implementation (such as Python string multiplication, nested loops, or helper functions) is fully credited regardless of whether it matches the reference implementation.
- **Partially Meets Expectations**: Produces $h-1$ or $h+1$ rows due to an off-by-one loop boundary, or exhibits unequal hash counts between the left and right pyramids.
- **Does Not Meet Expectations**: Fails to generate the double half-pyramid structure, prints a static shape, or produces output unrelated to the input height.
- **Feedback Guidance**: Use a loop to generate each row such that row $i$ consistently contains $i$ hashes on both the left and right pyramids.

---

### 4. Alignment, Gap Sizing, and Trailing Whitespace Control
- **Meets Expectations**: Aligns the bottom-left corner against the left edge of the terminal window by outputting exactly $(h - i)$ leading spaces on row $i$. Separates the two half-pyramids with a gap of exactly two spaces (`"  "`), and leaves no trailing whitespace after the right pyramid hashes.
- **Partially Meets Expectations**: Correctly prints the pyramid and gap but leaves trailing whitespace at the end of rows, or creates a gap of incorrect width (e.g., 1 space or 3 spaces).
- **Does Not Meet Expectations**: Omits leading spaces, omits the central two-space gap, or severely misaligns the pyramids.
- **Feedback Guidance**: For each row, print `(height - i) * " " + i * "#" + "  " + i * "#"`. Make sure no additional spaces are printed after the final hashes.
