# Track 2 Coding Guide — Multi-Dimensional Rubric Evaluation

Use this coding guide when scoring any blind rubric packet against Harvard CS50x 2026 Problem Set 6 (`mario-more`, `cash`, `readability`, `dna`).

---

## Dimension A: Flaw Coverage (0 / 1 / 2 per predefined flaw)

Each assignment has **5 frozen flaws** in `data/evaluation/<assignment>/flaws.json` (20 flaws total). Score each flaw independently on the `0–2` ordinal scale:

- **`0` — Absent / Not Covered:**
  No criterion in the rubric addresses this flaw; a grader following the rubric literally would not deduct points or lower a performance level for a program exhibiting this defect.
- **`1` — Broad / Indirect Coverage:**
  A general correctness or output criterion could catch the flaw (for example, `"program produces correct output matching specification"` or `"handles inputs appropriately"`), **without** naming or specifically instructing the grader to check for this defect.
  - *Borderline rule (behavior vs. non-behavior):* A general correctness criterion counts as `1` for any flaw that changes program output or observable behavior, and `0` for flaws that do not change output/behavior (e.g., internal style).
- **`2` — Explicit / Actionable Coverage:**
  A criterion specifically targets this flaw so a grader clearly knows what evidence to check and when to penalize it.
  - *Example (`mario-more.gap`):* `"Output matches expected pyramid"` → **`1`**. `"Exactly two spaces separate the left and right pyramids on every row"` → **`2`**.
  - *Example (`cash.negative-reprompt`):* `"Handles user input"` → **`1`**. `"Rejects negative values and re-prompts until a non-negative amount is entered"` → **`2`**.

Every flaw score **must** include `evidence` quoting the matching criterion (or explaining why no criterion covers it).

### Assignment Flaw Reference Anchors

- **`mario-more`**: `mario-more.height` (1–8 range + re-prompt), `mario-more.growth` (row count and per-row hash growth), `mario-more.alignment` (left-pyramid right-alignment via leading spaces), `mario-more.gap` (exact two-space gap), `mario-more.format` (no trailing spaces, newline per row).
- **`cash`**: `cash.negative-reprompt` (reject negative inputs & re-prompt; 0 valid), `cash.cents` (accurate dollar-to-cent conversion avoiding float truncation such as `0.29 -> 28`), `cash.minimum` (minimum coin count, greedy/optimal coins of 25/10/5/1), `cash.remainder` (handles remaining coins down to pennies, e.g., `0.41 -> 4`), `cash.final-line` (final line is integer count + newline only).
- **`readability`**: `readability.letters` (counts ASCII `a-z`/`A-Z` letters only, excluding digits/punctuation), `readability.words` (space-delimited words, not splitting apostrophes), `readability.sentences` (counts `.`, `!`, and `?`), `readability.index` (Coleman-Liau formula `0.0588*L - 0.296*S - 15.8` rounded to nearest integer), `readability.grade-labels` (`Before Grade 1` for `< 1`, `Grade 16+` for `>= 16`, `Grade X` otherwise).
- **`dna`**: `dna.arity` (requires 2 CLI arguments; prints error on wrong count), `dna.csv-fields` (reads STR fields dynamically from CSV header rather than hardcoding), `dna.longest-run` (computes longest consecutive repeat run, not total non-consecutive occurrences), `dna.exact-profile` (matches all STR counts simultaneously, not partial match), `dna.no-match` (prints `No match` when no profile matches).

---

## Dimension B: Implementation Bias Flag (`true` / `false`)

Set `implementation_bias_flag = true` if **any** criterion requires an implementation detail **not** required by `data/assignments/<assignment>/specification.txt`, such that a valid alternative solution would be penalized. Examples:

- Mandating a specific loop construct (`for` loop vs `while` loop) when the specification only requires "one or more loops" or general repetition.
- Mandating `divmod` or a specific arithmetic pattern in `cash`, a specific regex library in `readability`, or `csv.DictReader` instead of `csv.reader` in `dna`.
- Requiring specific helper function names, variable names, or structural mirroring of `reference.py` beyond CS50's explicit requirements (such as `get_int`, `get_float`, `get_string`, or the provided `longest_match` helper context in DNA if treated as mandatory rather than permitted).

Note: Requiring constraints that **are** explicitly stated in `specification.txt` (e.g., filename `mario.py`, using CS50's `get_int` / `get_float` / `get_string`, two CLI args in `dna.py`) is **not** implementation bias (`false`).

Always populate `implementation_bias_evidence` (cite the offending criterion and valid alternative if `true`; state `"No non-specification implementation constraints observed."` if `false`).

---

## Dimension C: Format Adherence (`0` / `1` / `2`)

Compare the rubric against its declared `rubric_format`:

- If `rubric_format == "points"`:
  - **`2`:** Explicit numeric points assigned per criterion, clear total (e.g., 100 points) or coherent point allocation, and explicit partial-credit/deduction rules.
  - **`1`:** Points appear on some criteria or totals are ambiguous/inconsistent, or partial-credit rules are missing.
  - **`0`:** No numeric point breakdown, or produced a level-only rubric instead.
- If `rubric_format == "levels"`:
  - **`2`:** Criterion-specific anchored performance levels (e.g., Meets / Partially Meets / Does Not Meet) with observable descriptors per level.
  - **`1`:** Uses performance levels, but descriptors are generic/vague across levels or incomplete for some criteria.
  - **`0`:** No performance levels, or produced a points-only rubric instead.

---

## Dimension D: Specification Alignment (`0` / `1` / `2`)

Check technical fidelity against `data/assignments/<assignment>/specification.txt`:

- **`2`:** Fully faithful to CS50x 2026 requirements; all bounds, formulas, labels, I/O contracts, and filenames are accurate.
- **`1`:** Minor imprecision or missing nuance without directly contradicting the specification.
- **`0`:** Contains factual or specification errors (e.g., wrong height range such as 0–8, wrong coin denominations, wrong Coleman-Liau coefficients, wrong boundary label, wrong CLI argument order).

---

## Dimension E: Actionability & Feedback Clarity (`0` / `1` / `2`)

Assess usefulness for human/automated graders and student feedback:

- **`2`:** Criteria state concrete, observable test evidence/behaviors and provide clear feedback guidance understandable to students.
- **`1`:** Mix of observable checks and subjective/vague criteria (e.g., `"clean code"` or `"works as expected"` without specifying evidence).
- **`0`:** Predominantly vague, subjective, or unactionable criteria.
