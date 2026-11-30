# Grading Rubric: CS50x Problem Set 6 — Sentimental Cash (Levels)

An analytic, level-based grading rubric for evaluating `cash.py`.

---

## Evaluation Criteria

### 1. User Input via CS50 Library (`get_float`)
- **Meets Expectations**: Uses `get_float` from the `cs50` library to request and read change owed in dollars from the user. Accurately accepts decimal and integer monetary values (e.g., `0.50`, `9.75`, `9`, `9.00`).
- **Partially Meets Expectations**: Prompts for float input but uses standard Python `input()` and manual float parsing instead of `get_float`, or introduces rigid formatting restrictions that reject valid float representations.
- **Does Not Meet Expectations**: Does not accept floating-point dollar amounts, expects inputs in raw cents directly from the user, or crashes when reading standard floating-point numbers.
- **Feedback Guidance**: Ensure you import and use `get_float` from `cs50` to capture dollar amounts seamlessly without expecting or stripping dollar signs.

---

### 2. Input Validation and Non-Negative Re-prompting
- **Meets Expectations**: Correctly validates that the input amount is non-negative ($\ge 0$). Continuously re-prompts the user if a negative value (e.g., `-1`, `-0.01`) is entered until a valid non-negative float is provided. Inputs of `0` or `0.00` are correctly accepted without re-prompting.
- **Partially Meets Expectations**: Re-prompts on negative values but terminates after a single invalid attempt rather than looping continuously, or incorrectly rejects `0` as invalid change owed.
- **Does Not Meet Expectations**: Accepts negative values directly without re-prompting, or enters an infinite loop even when provided a valid non-negative float.
- **Feedback Guidance**: Use a loop (such as `while True:` or `while amount < 0:`) to keep re-prompting whenever the input is negative. Remember that $0.00$ is a valid non-negative input that requires 0 coins.

---

### 3. Optimal Coin Selection Algorithm (Quarters, Dimes, Nickels, Pennies)
- **Meets Expectations**: Correctly determines the minimum number of coins needed using the standard denominations: 25¢ (quarters), 10¢ (dimes), 5¢ (nickels), and 1¢ (pennies). Any correct algorithmic approach (greedy subtractive loops, integer division/`divmod`, or iteration across denominations) is fully credited.
- **Partially Meets Expectations**: Implements coin calculation but skips or incorrectly values one denomination (e.g., uses only quarters, dimes, and pennies), leading to non-minimal or incorrect coin counts for certain totals.
- **Does Not Meet Expectations**: Fails to implement a valid coin change algorithm, uses non-standard denominations, or outputs incorrect coin counts for basic test cases.
- **Feedback Guidance**: Ensure your change algorithm greedily accounts for all four standard denominations in descending order (25¢, 10¢, 5¢, 1¢) so that the total coin count is minimal.

---

### 4. Precision and Floating-Point Handling
- **Meets Expectations**: Appropriately converts the dollar amount to an integer number of cents (e.g., using `round(amount * 100)` or equivalent accurate scaling) before computing change, preventing floating-point imprecision artifacts (such as `0.41` producing an extra penny or missing a nickel).
- **Partially Meets Expectations**: Converts dollars to cents or operates in floats without proper rounding, leading to precision failures on specific boundary cases (e.g., `0.41` calculating as 3 coins instead of 4 due to `40.99999999999999`).
- **Does Not Meet Expectations**: Ignores floating-point inaccuracies completely, causing frequent off-by-one errors across standard dollar amounts.
- **Feedback Guidance**: Because Python floating-point arithmetic can introduce subtle precision discrepancies (e.g., `4.2 * 100` resulting in `420.00000000000006`), always round dollars to the nearest integer cent count before calculating coins.

---

### 5. Output Format and Automation Conformance
- **Meets Expectations**: The final line of output consists strictly of the minimum number of coins as an integer followed by a newline, with no extraneous descriptive text (e.g., exactly `4`, not `Coins: 4` or `Total: 4 coins`).
- **Partially Meets Expectations**: Outputs the correct coin count but includes additional labels or text on the final line (e.g., `Coins: 4`), hindering automated testing parsers.
- **Does Not Meet Expectations**: Does not print the coin count, prints non-integer values, or fails to emit output to standard output.
- **Feedback Guidance**: For automated test compatibility, ensure the final output emitted by your program is solely the integer representing the total coin count.
