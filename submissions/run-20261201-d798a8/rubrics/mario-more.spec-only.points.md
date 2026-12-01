# Grading Rubric — CS50x 2026 Problem Set 6: Mario (More Comfortable), Python

**Format:** Point-based analytic rubric (100 points total)
**Submission:** `mario.py` in `sentimental-mario-more/`

## Grading principles

- Grade observable behavior first: run `python mario.py` with the inputs listed in the specification's "How to Test" section and compare output character for character.
- Require only what the specification states. Any loop type (`for`, `while`), string multiplication, string concatenation, `str.rjust`, f-strings, helper functions, or a `main()` function (or none) are all acceptable as long as the output and input handling are correct.
- Do not deduct twice for the same root cause. If one defect (e.g., an off-by-one in the row counter) breaks several criteria, deduct under the criterion that best describes it and apply at most a minor deduction elsewhere.

## Quick test table

| Input sequence | Expected behavior |
|---|---|
| `-1` | Rejected; user re-prompted |
| `0` | Rejected; user re-prompted |
| `9`, then `2` | `9` rejected and re-prompted; then the height-2 pyramid prints |
| `foo` | Rejected; user re-prompted |
| *(empty, just Enter)* | Rejected; user re-prompted |
| `1` | `#  #` |
| `2` | ` #  #` / `##  ##` |
| `8` | 8 rows; last row is `########  ########` |

In the expected output, the left half-pyramid is right-aligned (leading spaces), there are exactly two spaces between halves, and no characters follow the final `#` on any row.

---

## Criterion 1 — Obtaining the height with `get_int` (10 points)

The specification says to prompt the user for the height with `get_int`.

| Credit | Evidence |
|---|---|
| **10 (full)** | Height is obtained with `get_int` (from the CS50 library) and the value is used as an integer to drive the output. |
| **5–7 (partial)** | Height is read with another mechanism (e.g., `input()` + `int()`), but the program still behaves identically on all test inputs, including `foo` and empty input (no crash). |
| **1–4 (partial)** | Height is read with another mechanism and non-numeric or empty input crashes the program (e.g., unhandled `ValueError`). |
| **0 (none)** | No prompt for input, or the height is hard-coded. |

*Feedback guidance:* "The spec asks you to use `get_int`; it handles non-numeric input for you by re-prompting." / "Your program crashes on `foo` because `int()` raises a `ValueError`."

## Criterion 2 — Rejecting invalid heights and re-prompting (20 points)

Valid heights are integers 1 through 8 inclusive. Anything else must cause the program to ask again (repeatedly, until a valid value is entered).

| Credit | Evidence |
|---|---|
| **20 (full)** | `-1`, `0`, `9`, `foo`, and empty input are all rejected and the user is re-prompted; after `9` then `2`, the correct height-2 pyramid prints. Re-prompting continues for any number of consecutive invalid entries. Values 1 and 8 are accepted. |
| **12–16 (partial)** | One boundary is wrong (e.g., accepts `0`, accepts `9`, or rejects `8` / `1`), while other invalid inputs are handled. |
| **6–10 (partial)** | Only re-prompts once (a second invalid entry is accepted), or checks only one side of the range (only `< 1` or only `> 8`). |
| **1–5 (partial)** | Detects invalid input but exits, prints an error and stops, or prints something for invalid heights instead of re-prompting. |
| **0 (none)** | No validation; any integer is accepted and used. |

*Feedback guidance:* "Height 9 should be rejected; check that your condition covers both ends of 1–8." / "Use a loop so the prompt repeats as many times as needed, not just once."

## Criterion 3 — Correct pyramid structure (25 points)

For height *h*, exactly *h* rows are printed; row *i* (counting from 1 at the top) contains *i* hashes in the left half-pyramid and *i* hashes in the right half-pyramid.

| Credit | Evidence |
|---|---|
| **25 (full)** | Heights 1, 2, and 8 (and any other valid height) produce exactly *h* rows with the correct number of `#` in each half on each row. |
| **15–20 (partial)** | Shape is correct but off by one in a single dimension (e.g., *h*+1 or *h*−1 rows, or each row has one too many/few hashes), or only one half-pyramid is correct. |
| **8–14 (partial)** | Only one half-pyramid is printed (e.g., the Problem Set 1 "less comfortable" version), or the pyramid is inverted (widest row on top). |
| **1–7 (partial)** | Output contains hashes in some pyramid-like arrangement but rows are wrong for most heights. |
| **0 (none)** | No pyramid output, or output is hard-coded for a single height and wrong for others. |

*Feedback guidance:* "Row *i* should have *i* hashes on each side; check your loop range (`range(1, h + 1)` vs `range(h)`)." / "Your pyramid is upside-down; the widest row should be at the bottom."

## Criterion 4 — Left half-pyramid alignment (15 points)

The bottom-left corner aligns with the left edge of the terminal; the left half-pyramid is right-aligned using leading spaces (row *i* has *h − i* leading spaces).

| Credit | Evidence |
|---|---|
| **15 (full)** | Every row has exactly *h − i* leading spaces; the bottom row starts at column 0 with no leading space. |
| **8–12 (partial)** | Alignment is consistently off by one (e.g., an extra leading space on every row, so the bottom row is indented). |
| **3–7 (partial)** | Left half is left-aligned (no leading spaces) or leading spaces are incorrect on multiple rows. |
| **0 (none)** | No discernible alignment logic, or no pyramid printed. |

*Feedback guidance:* "The bottom row should touch the left edge of the terminal; you have one extra leading space on every line."

## Criterion 5 — Two-space gap between pyramids (10 points)

| Credit | Evidence |
|---|---|
| **10 (full)** | Exactly two spaces separate the left and right half-pyramids on every row. |
| **5 (partial)** | Gap is consistently present but the wrong width (e.g., one or three spaces), or is correct on some rows and not others. |
| **0 (none)** | No gap, or the two halves are not printed side by side. |

*Feedback guidance:* "The spec requires exactly two spaces between the pyramids."

## Criterion 6 — No trailing whitespace; clean line output (10 points)

| Credit | Evidence |
|---|---|
| **10 (full)** | No spaces (or other characters) after the last `#` on any row; each row ends with a single newline; no extra blank lines or extra text mixed into the pyramid output. |
| **5 (partial)** | Trailing spaces on some or all rows (e.g., right half padded to full width), or one extra blank line before/after the pyramid. |
| **0 (none)** | Output lines contain substantial extra characters (debug text, separators) that make the output fail to match. |

*Feedback guidance:* "check50 compares output exactly; remove the spaces after the last `#` on each row." / "Avoid padding the right pyramid—only the left one needs spaces."

## Criterion 7 — Python implementation runs correctly using `print` and loop(s) (10 points)

The specification asks for a Python program named `mario.py` that generates the pyramids with `print` and one or more loops.

| Credit | Evidence |
|---|---|
| **10 (full)** | `mario.py` runs with `python mario.py` without errors on all valid inputs; output is generated programmatically with `print` and at least one loop (any construct, including a loop whose body uses string multiplication). |
| **5–7 (partial)** | Minor issues: wrong filename/folder that requires renaming to run, or the program prints the output correctly but crashes or raises an error afterward. |
| **1–4 (partial)** | Output for each height is produced by a chain of hard-coded `if`/`elif` cases with literal strings rather than loop-generated rows, even if correct. |
| **0 (none)** | Not a working Python program (syntax error, written in C, or fails to run). |

*Feedback guidance:* "Generate each row in a loop rather than writing out each pyramid by hand."

---

## Score summary

| Criterion | Points |
|---|---|
| 1. Height via `get_int` | 10 |
| 2. Invalid input rejection and re-prompt | 20 |
| 3. Pyramid structure | 25 |
| 4. Left alignment | 15 |
| 5. Two-space gap | 10 |
| 6. No trailing whitespace | 10 |
| 7. Runs in Python with `print` + loop(s) | 10 |
| **Total** | **100** |

**Not grounds for deduction:** choice of loop construct, use or absence of helper functions or `main()`, variable names, prompt wording (e.g., `"Height: "` vs other text), comments, or style choices not mandated by the specification.
