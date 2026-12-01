# Mario (More Comfortable) — Level-Based Analytic Rubric

CS50x 2026 · Problem Set 6 (Python) · `sentimental-mario-more/mario.py`

**Performance levels per criterion:** Meets Expectations (ME) · Partially Meets Expectations (PME) · Does Not Meet Expectations (DNME)

## Grader guidance

- Requirements come only from the official specification: prompt with `get_int` for a height of 1–8 inclusive; re-prompt on anything else; print two right/left-facing half-pyramids with `print` and one or more loops; bottom-left corner at the terminal edge; exactly two spaces between halves; no trailing spaces.
- The provided reference solution (validation `while` loop + single `for` loop building each row with string multiplication) illustrates **one** correct approach. Nested loops, `while`-based row loops, `rjust`/`ljust`, f-string formatting, helper functions, and programs without `main()` are equally valid. Never lower a level because code differs structurally from the reference.
- Evidence comes from running the specification's test inputs: `-1`, `0`, `1`, `2`, `8`, `9` then `2`, `foo`, and empty input.

---

### 1. Prompting for height with `get_int`

| Level | Evidence |
|---|---|
| **ME** | Height obtained via `get_int`; the integer controls output. |
| **PME** | Another input method is used (e.g., `input()` + conversion); numeric inputs work, but behavior on `foo` or empty input may differ or crash. |
| **DNME** | No prompt, or height is hard-coded. |

Feedback: "Switch to `get_int` as specified; it already re-prompts for non-integer input."

### 2. Rejecting out-of-range or non-integer input

| Level | Evidence |
|---|---|
| **ME** | `-1`, `0`, `9`, `foo`, empty input → prompt reappears each time, for as many attempts as needed; `1` and `8` accepted; `9` then `2` prints the height-2 pyramid. |
| **PME** | One defect: an inclusive/exclusive boundary error (`0` or `9` accepted, `1` or `8` rejected), only a single re-prompt, or only one side of the range checked. |
| **DNME** | Invalid values are used to draw output, the program terminates instead of re-prompting, or no validation exists. |

Feedback: "Valid heights are 1 through 8 *inclusive*; loop until the user complies."

### 3. Pyramid geometry

| Level | Evidence |
|---|---|
| **ME** | *h* rows; row *i* contains *i* hashes on the left and *i* on the right, for every valid *h* (verified at 1, 2, 8). |
| **PME** | Recognizable double pyramid with one systematic error (off-by-one in rows or hashes, inverted orientation, or one half missing/wrong). |
| **DNME** | Output does not form the two half-pyramids, or only a hard-coded height is correct. |

Feedback: "Your top row has two hashes per side; it should have one."

### 4. Alignment to the terminal's left edge

| Level | Evidence |
|---|---|
| **ME** | Row *i* has *h − i* leading spaces; the bottom row has none. |
| **PME** | Leading spaces present but consistently off by one or incorrect on some rows. |
| **DNME** | No leading-space padding (left half left-aligned) or chaotic alignment. |

Feedback: "Pad the left side with `height - row` spaces so the bottom row starts at column 0."

### 5. Gap between the half-pyramids

| Level | Evidence |
|---|---|
| **ME** | Exactly two spaces between halves on every row. |
| **PME** | Gap of the wrong width or inconsistent between rows. |
| **DNME** | No gap, or halves not printed on the same lines. |

Feedback: "Make the gap exactly two spaces."

### 6. Exact line formatting (no trailing whitespace)

| Level | Evidence |
|---|---|
| **ME** | Each line ends immediately after its last `#` followed by a newline; no additional blank lines or text. |
| **PME** | Trailing spaces on some/all lines or a single extra blank line; otherwise correct. |
| **DNME** | Extra text/characters on most rows prevent matching the expected output. |

Feedback: "Remove the trailing spaces at the end of each row."

### 7. Python program structure required by the spec (`print` + loop[s])

| Level | Evidence |
|---|---|
| **ME** | `python mario.py` runs without errors; rows are produced by `print` inside one or more loops of any kind. |
| **PME** | Program runs but has a wrong filename/folder, raises an error after printing, or relies on hard-coded per-height output instead of loop-generated rows. |
| **DNME** | Does not run (syntax error, not Python) or prints nothing meaningful. |

Feedback: "Generate each row with a loop so any height from 1 to 8 works."

---

## Summary judgment

| Overall | Condition |
|---|---|
| **Meets Expectations** | Criteria 2–6 at ME; criteria 1 and 7 at ME or PME. |
| **Partially Meets Expectations** | Program runs and draws a recognizable double pyramid, with at least one criterion at PME or a single DNME outside criteria 2–3. |
| **Does Not Meet Expectations** | Program fails to run, or criterion 2 or 3 is at DNME together with any other DNME. |

Structure, naming, loop choice, and prompt text that differ from the reference are never evidence for a lower level.
