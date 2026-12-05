# Grading Rubric: CS50x Problem Set 6 — Sentimental Cash (Reference-Informed Levels)

An analytic, level-based grading rubric for evaluating `cash.py`.

---

## Evaluation Criteria

### 1. CS50 Library Input Gathering (`get_float`)
- **Meets Expectations**: Uses `get_float` from the `cs50` library to obtain the change owed in dollars from the user. Accurately handles both floating-point and integer representations of monetary inputs (e.g., `0.50`, `9.75`, `9.00`, `9`).
- **Partially Meets Expectations**: Solicits user input using standard Python `input()` and converts it manually via `float()`, or includes strict formatting checks that reject valid numeric input.
- **Does Not Meet Expectations**: Does not prompt for float input, assumes user inputs raw cents directly, or crashes when reading input.
- **Feedback Guidance**: Use `from cs50 import get_float` to prompt for input so that standard floating-point dollar amounts are automatically handled.

---

### 2. Input Re-prompting on Negative Amounts
- **Meets Expectations**: Validates that the input amount is non-negative ($\ge 0$). Continuously re-prompts the user with `get_float` whenever a negative value is entered (e.g., `-1`, `-0.01`) until a non-negative amount is provided. Inputs of `0` or `0.00` are recognized as valid and proceed immediately.
- **Partially Meets Expectations**: Re-prompts once upon receiving a negative value but does not loop repeatedly until valid, or incorrectly treats `0` as an invalid input.
- **Does Not Meet Expectations**: Accepts negative numbers without re-prompting, or enters an infinite loop on valid non-negative inputs.
- **Feedback Guidance**: Employ a loop (e.g., `while amount < 0:` or `while True:`) to re-prompt until the user provides an amount greater than or equal to 0.

---

### 3. Minimum Coin Calculation Algorithm
- **Meets Expectations**: Correctly calculates the minimal total number of coins using quarters (25¢), dimes (10¢), nickels (5¢), and pennies (1¢). Any functionally correct algorithm—such as greedy subtraction with `while` loops, integer division (`//` and `%`), `divmod`, or helper functions—is fully accepted regardless of whether it matches the reference implementation.
- **Partially Meets Expectations**: Calculates change but omits or incorrectly applies one denomination (e.g., missing dimes or nickels), resulting in suboptimal or incorrect coin counts for certain inputs.
- **Does Not Meet Expectations**: Fails to compute the correct coin counts for standard change amounts, uses incorrect coin values, or does not implement a greedy change algorithm.
- **Feedback Guidance**: Ensure all four denominations (25¢, 10¢, 5¢, 1¢) are evaluated in descending order so that the largest possible coin is used at each step.

---

### 4. Floating-Point Precision & Cent Conversion
- **Meets Expectations**: Accurately scales the dollar input to cents as an integer using `round(amount * 100)` or equivalent precision-safe calculation before computing coins, preventing binary floating-point representation bugs (such as `0.41` resulting in incorrect coin counts).
- **Partially Meets Expectations**: Multiplies by 100 without explicit rounding or uses truncation (`int(amount * 100)`), leading to edge-case failures due to floating-point imprecision.
- **Does Not Meet Expectations**: Computes coins directly using floating-point subtraction without mitigating precision errors, leading to frequent off-by-one errors.
- **Feedback Guidance**: Floating-point numbers can produce imprecise representations (e.g., `4.2 * 100` becoming `420.00000000000006`). Convert dollars to cents using `round(amount * 100)` prior to calculating change.

---

### 5. Final Output Specification Compliance
- **Meets Expectations**: The final line of output contains solely the minimum number of coins as an integer followed by a newline, with no additional labels, prefixes, or formatting.
- **Partially Meets Expectations**: Computes the correct integer coin count but outputs additional text on the final line (e.g., `Coins: 4`), hindering automated testing parsers.
- **Does Not Meet Expectations**: Does not print the coin count, prints non-integer outputs, or fails to emit a newline.
- **Feedback Guidance**: Ensure the final print call outputs only the integer count (e.g., `print(coins)`) as required for automated grading.
