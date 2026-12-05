# Grading Rubric: CS50x Problem Set 6 — Sentimental Mario (More) (Reference-Informed Points)

A 100-point analytic grading rubric for evaluating `mario.py`.

---

## Rubric Breakdown Summary

| Criterion | Max Points |
| :--- | :--- |
| 1. User Input Handling with CS50 `get_int` | 20 |
| 2. Input Validation and Range Enforcement ($1 \le h \le 8$) | 25 |
| 3. Double Half-Pyramid Generation and Scaling | 25 |
| 4. Alignment, Two-Space Gap, and Trailing Whitespace | 30 |
| **Total** | **100** |

---

## Detailed Grading Criteria

### 1. User Input Handling with CS50 `get_int` (20 Points)
Evaluates whether the program requests and captures the pyramid height using `get_int` from the `cs50` library.
- **Full Credit (20 pts)**: Imports and uses `get_int` from `cs50` to prompt the user. Accurately receives integer inputs.
- **Partial Credit (10 pts)**: Solicits input using standard Python `input()` and manually casts with `int()`, or handles non-integer inputs inconsistently with `get_int`.
- **Zero Credit (0 pts)**: Fails to prompt for input, hardcodes the height value, or throws unhandled exceptions during execution.
- **Feedback Guidance**: Use `from cs50 import get_int` to prompt the user and safely capture the integer height.

---

### 2. Input Validation and Range Enforcement (25 Points)
Evaluates whether the program restricts inputs strictly to integers between 1 and 8, inclusive, re-prompting until compliant.
- **Full Credit (25 pts)**: Loops continuously and re-prompts whenever the user enters an integer $< 1$ (e.g., `-1`, `0`), $> 8$ (e.g., `9`), a non-numeric string (e.g., `foo`), or an empty string. Accepts boundary values `1` and `8` without re-prompting.
- **Partial Credit (10 pts)**:
  - Re-prompts once upon receiving invalid input but does not loop indefinitely until valid (-15 pts).
  - OR exhibits boundary check errors, such as rejecting valid `1` or `8`, or accepting `0` or `9` (-15 pts).
- **Zero Credit (0 pts)**: Accepts inputs outside $1 \le h \le 8$ without re-prompting, or enters an infinite loop on valid inputs.
- **Feedback Guidance**: Ensure your validation loop condition continues prompting while `height < 1 or height > 8`. Both 1 and 8 must be accepted as valid.

---

### 3. Double Half-Pyramid Generation and Scaling (25 Points)
Evaluates whether the program generates the correct number of rows and hashes using loops and `print`.
- **Full Credit (25 pts)**: For an input height $h$, prints exactly $h$ lines of output. On line $i$ (1-indexed), prints $i$ hashes for the left pyramid and $i$ hashes for the right pyramid. Valid alternative Python constructs (such as string multiplication, nested loops, list joins, or helper functions) receive full credit regardless of whether they match the reference solution.
- **Partial Credit (10 pts)**:
  - Prints $h-1$ or $h+1$ lines due to an off-by-one loop boundary (-15 pts).
  - OR hashes do not scale correctly across rows (e.g., left and right hash counts differ) (-15 pts).
- **Zero Credit (0 pts)**: Does not print a pyramid, outputs static/hardcoded shapes, or produces output unrelated to the input height.
- **Feedback Guidance**: Use a loop over `range(1, height + 1)` so that each row $i$ has $i$ hashes on both sides of the gap.

---

### 4. Alignment, Two-Space Gap, and Trailing Whitespace (30 Points)
Evaluates horizontal alignment, leading space calculations, central gap width, and trailing whitespace.
- **Full Credit (30 pts)**:
  - Aligns the bottom-left corner against the left edge of the terminal window by outputting $(h - i)$ leading spaces on row $i$.
  - Separates the two pyramids with a gap of exactly two spaces (`"  "`).
  - Emits no extra trailing whitespace after the right pyramid hashes on any line.
- **Partial Credit (15 pts)**:
  - Aligns and gaps correctly, but leaves trailing spaces after the right pyramid hashes (-15 pts).
  - OR gap between pyramids is not exactly two spaces (e.g., 1 space or 3 spaces) (-15 pts).
  - OR left pyramid is misaligned due to incorrect leading space count (-15 pts).
- **Zero Credit (0 pts)**: Omits leading spaces entirely, omits the central gap, or exhibits severe formatting failure.
- **Feedback Guidance**: Ensure each row prints `(height - i) * " " + i * "#" + "  " + i * "#"`. Check that no spaces are appended after the final hashes before the newline.
