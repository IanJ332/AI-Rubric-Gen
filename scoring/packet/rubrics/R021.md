# Grading Rubric: CS50x Problem Set 6 — Sentimental Cash (Points)

A 100-point analytic grading rubric for evaluating `cash.py`.

---

## Rubric Breakdown Summary

| Criterion | Max Points |
| :--- | :--- |
| 1. User Input Handling with CS50 `get_float` | 20 |
| 2. Input Validation and Non-Negative Value Re-prompting | 20 |
| 3. Minimum Coin Calculation Algorithm | 30 |
| 4. Floating-Point Precision and Cent Conversion | 15 |
| 5. Final Output Formatting Conformance | 15 |
| **Total** | **100** |

---

## Detailed Grading Criteria

### 1. User Input Handling with CS50 `get_float` (20 Points)
Evaluates whether the program captures the user's input amount in dollars using the mandated CS50 Library function.
- **Full Credit (20 pts)**: Properly imports and calls `get_float` from `cs50` to retrieve the change owed. Seamlessly accepts valid float or integer representations of currency (e.g., `0.50`, `9.75`, `9`).
- **Partial Credit (10 pts)**: Prompts for input using standard Python `input()` with manual float conversion instead of importing `get_float`, or imposes unneeded custom string validation that breaks on valid numbers.
- **Zero Credit (0 pts)**: Fails to capture user input, assumes input is in cents without converting, or causes an unhandled exception when valid numerical input is provided.
- **Feedback Guidance**: Use `from cs50 import get_float` to prompt the user for the dollar amount owed.

---

### 2. Input Validation and Non-Negative Value Re-prompting (20 Points)
Evaluates whether the program enforces non-negative inputs as required by the specification.
- **Full Credit (20 pts)**: Uses a loop to continuously re-prompt whenever the user supplies a negative number (e.g., `-1`, `-0.50`). Allows non-negative inputs $\ge 0$ (including `0` or `0.00`) to proceed immediately.
- **Partial Credit (10 pts)**:
  - Detects negative input and re-prompts once, but does not loop indefinitely until valid input is given (-10 pts).
  - OR incorrectly rejects `0` or `0.00` by treating zero as invalid (-10 pts).
- **Zero Credit (0 pts)**: Accepts negative numbers without re-prompting, or enters an unconditional infinite loop on valid non-negative inputs.
- **Feedback Guidance**: Ensure your input loop checks if the amount is strictly less than 0 (`amount < 0`) so that zero is treated as valid change owed.

---

### 3. Minimum Coin Calculation Algorithm (30 Points)
Evaluates whether the greedy algorithm correctly minimizes the number of coins across quarters (25¢), dimes (10¢), nickels (5¢), and pennies (1¢).
- **Full Credit (30 pts)**: Correctly calculates the minimum total coins for all valid inputs. Any functionally valid implementation—including greedy while-loops, integer division (`//`), `divmod`, or list iteration—receives full credit.
- **Partial Credit (15 pts)**:
  - Correctly calculates coins for quarters and pennies, but omits or miscalculates dimes or nickels (-15 pts).
  - OR logic occasionally results in a suboptimal coin count that is not minimal (-15 pts).
- **Zero Credit (0 pts)**: Fails to compute the correct coin count on standard test cases (e.g., `0.41`, `0.01`, `0.15`), or lacks a working coin determination routine.
- **Feedback Guidance**: Make sure your change algorithm checks coins in descending order: first quarters (25¢), then dimes (10¢), then nickels (5¢), and finally pennies (1¢).

---

### 4. Floating-Point Precision and Cent Conversion (15 Points)
Evaluates whether the program avoids binary floating-point representation bugs when processing dollars and cents.
- **Full Credit (15 pts)**: Correctly scales dollars to integer cents (e.g., using `round(amount * 100)`) before determining coin counts, guaranteeing exact results on boundary values like `0.41` (which should yield 4 coins).
- **Partial Credit (5 pts)**: Converts to cents by simple multiplication (`amount * 100`) or `int(amount * 100)` without rounding, leading to precision loss on certain floating-point values (e.g., yielding 3 coins instead of 4 for `0.41`).
- **Zero Credit (0 pts)**: Performs repeated float subtraction directly with `0.25`, `0.10`, `0.05`, `0.01`, causing accumulation of floating-point inaccuracies and broken coin counts.
- **Feedback Guidance**: Always convert floating-point dollars to integer cents with `round(amount * 100)` before performing coin calculations to avoid binary floating-point inaccuracy.

---

### 5. Final Output Formatting Conformance (15 Points)
Evaluates whether the final output adheres strictly to the automated testing specification.
- **Full Credit (15 pts)**: The final line printed to standard output is solely the integer representing the minimum number of coins, followed by a newline.
- **Partial Credit (5 pts)**: Prints the correct coin total, but prefixes or suffixes it with explanatory text (e.g., `Coins: 4` or `Total coins: 4`), violating the automated test specification.
- **Zero Credit (0 pts)**: Does not print any coin total, prints the wrong data type (e.g., a float like `4.0`), or terminates with an error before printing.
- **Feedback Guidance**: Ensure the last line printed by your program is simply `print(coins)` so that automated grading tools can parse the integer directly.
