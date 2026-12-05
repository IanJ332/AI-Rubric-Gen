# Grading Rubric: CS50x Problem Set 6 — Sentimental Mario (More) (Points)

A 100-point analytic grading rubric for evaluating `mario.py`.

---

## Rubric Breakdown Summary

| Criterion | Max Points |
| :--- | :--- |
| 1. User Input via CS50 `get_int` | 20 |
| 2. Input Validation and Range Enforcement ($1 \le h \le 8$) | 25 |
| 3. Double Half-Pyramid Structure and Row Progression | 25 |
| 4. Spacing, Alignment, Gap Sizing, and Trailing Whitespace | 30 |
| **Total** | **100** |

---

## Detailed Grading Criteria

### 1. User Input via CS50 `get_int` (20 Points)
Evaluates whether the program requests and captures the pyramid height using `get_int` from the `cs50` library.
- **Full Credit (20 pts)**: Imports and uses `get_int` from `cs50` to prompt the user for the half-pyramid's height. Correctly captures integer values.
- **Partial Credit (10 pts)**: Solicits input using standard Python `input()` and manually casts via `int()`, or handles non-integer inputs inconsistently with `get_int`.
- **Zero Credit (0 pts)**: Fails to prompt for input, hardcodes the height value, or throws unhandled exceptions during execution.
- **Feedback Guidance**: Use `from cs50 import get_int` to prompt the user for an integer height.

---

### 2. Input Validation and Range Enforcement (25 Points)
Evaluates whether the program restricts acceptable inputs strictly to integers between 1 and 8, inclusive, re-prompting until the user complies.
- **Full Credit (25 pts)**: Loops continuously and re-prompts whenever the user enters a value $< 1$ (e.g., `0`, `-1`), a value $> 8$ (e.g., `9`), a non-numeric string (e.g., `foo`), or an empty input. Accepts boundary values `1` and `8` without re-prompting.
- **Partial Credit (10 pts)**:
  - Validates the range but only prompts once rather than continuously looping until valid (-15 pts).
  - OR exhibits boundary check errors, such as rejecting valid `1` or `8`, or accepting `0` or `9` (-15 pts).
- **Zero Credit (0 pts)**: Accepts inputs outside $1 \le h \le 8$ without re-prompting, or enters an infinite loop on valid input values.
- **Feedback Guidance**: Ensure your validation condition re-prompts while `height < 1 or height > 8`. Both 1 and 8 are valid inputs.

---

### 3. Double Half-Pyramid Structure and Row Progression (25 Points)
Evaluates whether the program generates the correct number of rows and hashes using loops and `print`.
- **Full Credit (25 pts)**: For an input height $h$, prints exactly $h$ lines of output. On line $i$ (1-indexed), prints exactly $i$ hashes for the left pyramid and $i$ hashes for the right pyramid. Any loop structure (e.g., `for`, `while`, nested loops) receives full credit.
- **Partial Credit (10 pts)**:
  - Prints $h-1$ or $h+1$ lines due to an off-by-one loop boundary (-15 pts).
  - OR hashes do not scale correctly across rows (e.g., left and right hash counts do not match) (-15 pts).
- **Zero Credit (0 pts)**: Does not print a pyramid, outputs static/hardcoded shapes, or produces fewer/more rows completely detached from $h$.
- **Feedback Guidance**: Use a loop over the range `1` to `height + 1` so that each row $i$ prints $i$ hashes on both sides of the gap.

---

### 4. Spacing, Alignment, Gap Sizing, and Trailing Whitespace (30 Points)
Evaluates the visual formatting, horizontal alignment, central gap size, and lack of trailing whitespace.
- **Full Credit (30 pts)**:
  - Accurately aligns the bottom-left corner against the left edge of the terminal by printing $(h - i)$ leading spaces on row $i$.
  - Places exactly two spaces (`"  "`) between the left and right pyramids on every row.
  - Leaves zero trailing spaces after the right pyramid hashes on every row.
- **Partial Credit (15 pts)**:
  - Left-aligns and gaps correctly, but leaves trailing spaces after the right pyramid hashes (-15 pts).
  - OR central gap between pyramids is not exactly two spaces (e.g., 1 space or 3 spaces) (-15 pts).
  - OR left pyramid is misaligned due to incorrect leading space count (-15 pts).
- **Zero Credit (0 pts)**: Omits leading spaces entirely (left-aligning the tops of both pyramids), omits the central gap, or exhibits severe formatting failure.
- **Feedback Guidance**: Construct each line string as `(" " * (height - i)) + ("#" * i) + "  " + ("#" * i)`. Ensure no extra spaces are appended at the end of the line.
