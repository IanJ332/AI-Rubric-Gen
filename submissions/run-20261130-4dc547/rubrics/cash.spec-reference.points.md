# Grading Rubric: CS50x Problem Set 6 — Sentimental Cash (Reference-Informed Points)

A 100-point analytic grading rubric for evaluating `cash.py`.

---

## Rubric Breakdown Summary

| Criterion | Max Points |
| :--- | :--- |
| 1. User Input Handling with CS50 `get_float` | 20 |
| 2. Input Validation and Non-Negative Value Re-prompting | 20 |
| 3. Minimum Coin Calculation Algorithm | 30 |
| 4. Floating-Point Precision and Cent Conversion | 15 |
| 5. Final Line Output Formatting Conformance | 15 |
| **Total** | **100** |

---

## Detailed Grading Criteria

### 1. User Input Handling with CS50 `get_float` (20 Points)
Evaluates whether the program requests and captures user input in dollars using `get_float` from the `cs50` library.
- **Full Credit (20 pts)**: Imports and utilizes `get_float` from `cs50` to prompt the user. Accurately receives standard decimal and integer dollar representations (e.g., `0.50`, `9.75`, `9.00`, `9`).
- **Partial Credit (10 pts)**: Solicits input using standard Python `input()` and converts it manually via `float()`, or adds extraneous validation that rejects valid numeric dollar values.
- **Zero Credit (0 pts)**: Fails to obtain user input, assumes input is already in cents, or crashes during input capture.
- **Feedback Guidance**: Use `from cs50 import get_float` to obtain float values representing change owed in dollars.

---

### 2. Input Validation and Non-Negative Value Re-prompting (20 Points)
Evaluates whether the program re-prompts the user until a non-negative amount is provided.
- **Full Credit (20 pts)**: Uses a loop structure (e.g., `while` loop) that repeatedly prompts the user if a negative float (e.g., `-1`, `-0.50`) is entered. Accepts `0` or `0.00` immediately as valid input.
- **Partial Credit (10 pts)**:
  - Re-prompts once upon encountering negative input but terminates or fails to loop indefinitely until valid input is entered (-10 pts).
  - OR incorrectly rejects `0` or `0.00`, re-prompting when change is zero (-10 pts).
- **Zero Credit (0 pts)**: Accepts negative numbers without re-prompting, or enters an infinite loop when given valid non-negative inputs.
- **Feedback Guidance**: Structure your validation loop so that it continues asking for input as long as `amount < 0`. Ensure `0` is accepted as a valid non-negative amount.

---

### 3. Minimum Coin Calculation Algorithm (30 Points)
Evaluates whether the program correctly calculates the minimum number of coins using standard denominations: 25¢, 10¢, 5¢, and 1¢.
- **Full Credit (30 pts)**: Correctly computes the minimal coin count for all test cases. Alternative approaches (such as iterative subtraction with loops, modulo/division with `divmod`, or helper functions) receive full credit regardless of whether they mirror the reference implementation.
- **Partial Credit (15 pts)**:
  - Correctly calculates quarters and pennies but omits or miscalculates dimes or nickels (-15 pts).
  - OR logic occasionally produces a non-minimal valid coin combination (-15 pts).
- **Zero Credit (0 pts)**: Fails to compute correct coin totals for basic test inputs (e.g., `0.41`, `0.15`), uses incorrect coin values, or does not implement a greedy algorithm.
- **Feedback Guidance**: Implement a greedy algorithm that determines the maximum number of quarters first, followed in sequence by dimes, nickels, and pennies.

---

### 4. Floating-Point Precision and Cent Conversion (15 Points)
Evaluates whether the program avoids floating-point inaccuracies when converting dollars to cents.
- **Full Credit (15 pts)**: Safely converts the dollar amount to an integer number of cents using `round(amount * 100)` or equivalent precision-safe calculation, ensuring boundary values like `0.41` yield exactly 4 coins.
- **Partial Credit (5 pts)**: Converts to cents by unrounded multiplication (`amount * 100`) or direct integer truncation (`int(amount * 100)`), causing off-by-one errors on certain float values due to floating-point imprecision.
- **Zero Credit (0 pts)**: Performs calculations directly using floating-point subtraction without mitigating precision errors, leading to frequent off-by-one errors.
- **Feedback Guidance**: Due to floating-point representation limits in Python, always round the scaled dollar amount to integer cents (e.g., `round(amount * 100)`) before calculating coin counts.

---

### 5. Final Line Output Formatting Conformance (15 Points)
Evaluates whether the program's final output conforms to automated testing requirements.
- **Full Credit (15 pts)**: The final line printed to standard output is strictly an integer representing the minimum number of coins, followed by a newline, with no additional text or formatting.
- **Partial Credit (5 pts)**: Outputs the correct integer coin count, but includes additional text or prefixes (e.g., `Coins: 4` or `Total: 4`), hindering automated testing parsers.
- **Zero Credit (0 pts)**: Fails to print the coin count, prints non-integer output, or crashes prior to printing.
- **Feedback Guidance**: Ensure the final print call outputs only the total coin count as an integer followed by a newline (e.g., `print(coins)`).
