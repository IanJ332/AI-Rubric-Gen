# Grading Rubric — CS50x 2026 Problem Set 6: Mario (More Comfortable), Python

**Format:** Level-based analytic rubric
**Levels:** Meets Expectations · Partially Meets Expectations · Does Not Meet Expectations
**Submission:** `mario.py` in `sentimental-mario-more/`

## How to apply this rubric

1. Run `python mario.py` with each input from the specification's testing list: `-1`, `0`, `1`, `2`, `8`, `9` followed by `2`, `foo`, and an empty line.
2. Compare output exactly, including spaces. Expected output for height 2:

   ```
    #  #
   ##  ##
   ```

   For height 8 the bottom row is `########  ########` and the top row is seven spaces followed by `#  #`.
3. Judge each criterion independently on observable evidence. Do not require any particular loop type, string-building technique, helper function, or program structure; the specification mandates only `get_int` for input, `print` with one or more loops for output, and the exact output format.

---

## Criterion A — Height input using `get_int`

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | The program prompts for the height with `get_int` and uses the returned integer as the pyramid height. |
| **Partially Meets Expectations** | The program prompts for height using a different method (e.g., `input()` with `int()`), behaving correctly for numeric input; non-numeric or empty input may be mishandled. |
| **Does Not Meet Expectations** | No prompt is made, or the height is fixed in the code. |

*Feedback:* "Use `get_int` as the spec asks—it automatically re-prompts on text such as `foo`."

## Criterion B — Validation and re-prompting (range 1–8 inclusive)

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | `-1`, `0`, `9`, `foo`, and empty input each cause the prompt to reappear; re-prompting repeats for any number of consecutive invalid entries; `1` and `8` are accepted; entering `9` then `2` yields the correct height-2 output. |
| **Partially Meets Expectations** | Most invalid inputs are rejected but there is a single boundary or repetition flaw: e.g., `0` or `9` accepted, `8` rejected, or only one re-prompt before an invalid value is used. |
| **Does Not Meet Expectations** | Invalid heights are used to print output, cause the program to exit or crash, or no validation exists. |

*Feedback:* "Your check should keep asking while the height is less than 1 or greater than 8." / "After a second invalid input your program continued—use a loop instead of a single `if`."

## Criterion C — Pyramid shape (row count and hashes per row)

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | For every valid height *h*, exactly *h* rows print; row *i* (top = 1) has *i* `#` characters in each half. |
| **Partially Meets Expectations** | The shape is recognizable but has one systematic error: an off-by-one in row count or hash count, an inverted pyramid, or only one of the two half-pyramids. |
| **Does Not Meet Expectations** | Output does not resemble the required pair of half-pyramids, or is correct only for a hard-coded height. |

*Feedback:* "Row 1 should have one hash on each side, and the bottom row *h* hashes; check your loop bounds."

## Criterion D — Left alignment of the left half-pyramid

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | Row *i* begins with exactly *h − i* spaces; the bottom row begins at the terminal's left edge with no leading space. |
| **Partially Meets Expectations** | Right-alignment is attempted but consistently shifted (e.g., one extra leading space per row) or wrong on some rows. |
| **Does Not Meet Expectations** | The left half-pyramid is not right-aligned at all (no leading spaces), or alignment is absent/random. |

*Feedback:* "The bottom-left corner must touch the left edge of the terminal."

## Criterion E — Two-space gap

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | Exactly two spaces separate the halves on every row. |
| **Partially Meets Expectations** | A gap exists but is the wrong width or inconsistent across rows. |
| **Does Not Meet Expectations** | No gap, or the halves are not on the same rows. |

*Feedback:* "Use exactly two spaces between the left and right pyramids."

## Criterion F — No trailing spaces / exact line format

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | Nothing follows the last `#` on any row; each row ends with one newline; no extraneous lines or text in the pyramid output. |
| **Partially Meets Expectations** | Rows are otherwise correct but some or all have trailing spaces, or there is a single extra blank line. |
| **Does Not Meet Expectations** | Output includes extra characters or text that prevents an exact match on most rows. |

*Feedback:* "Remove spaces after the right-hand pyramid; only the left side should be padded."

## Criterion G — Working Python program generating output with `print` and loop(s)

| Level | Observable evidence |
|---|---|
| **Meets Expectations** | `mario.py` runs under `python` without errors for all valid heights; rows are generated by `print` inside one or more loops (any loop form; string multiplication or `rjust` inside a loop is fine). |
| **Partially Meets Expectations** | Program works but has a packaging or robustness issue (wrong file/folder name, trailing runtime error after output), or output is assembled by hard-coded per-height cases rather than generated by a loop. |
| **Does Not Meet Expectations** | The file does not run (syntax error, wrong language) or produces no pyramid. |

*Feedback:* "Build each row inside a loop so the program works for every height 1–8."

---

## Overall determination (optional summary)

- **Meets Expectations overall:** Criteria B, C, D, E, and F are all at Meets Expectations, and A and G are at least Partially Meets.
- **Partially Meets Expectations overall:** The program runs and prints a recognizable double pyramid, but one or more criteria are at Partially Meets or one non-core criterion is at Does Not Meet.
- **Does Not Meet Expectations overall:** The program does not run, or two or more of B–F are at Does Not Meet.

**Never penalize:** loop type, use of helper functions or `main()`, variable names, prompt text, comments, or other design choices the specification does not mandate.
