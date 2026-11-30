# Grading Rubric: CS50x Problem Set 6 — DNA (Reference-Informed Levels)

An analytic, level-based grading rubric for evaluating `dna.py`.

---

## Evaluation Criteria

### 1. Command-Line Argument Verification and Error Handling
- **Meets Expectations**: Checks that exactly two command-line arguments are provided (`len(sys.argv) == 3`). Prints an informative error message using `print` and halts execution cleanly if executed with an incorrect number of arguments.
- **Partially Meets Expectations**: Checks command-line arguments but validates for the wrong argument count, or raises an unhandled `IndexError` when invoked with no arguments before validating.
- **Does Not Meet Expectations**: Omits command-line argument validation, hardcodes filenames, or crashes unconditionally.
- **Feedback Guidance**: Verify `if len(sys.argv) != 3:` at the start of your program, print an error message with `print()`, and exit cleanly.

---

### 2. File Ingestion & Dynamic STR Extraction
- **Meets Expectations**: Opens and loads the CSV database and DNA sequence file into memory. Dynamically extracts the list of STR names from the CSV header row (excluding `name`). Functionally valid alternatives to the reference approach (e.g., using `csv.reader` vs `csv.DictReader`, manual file reading, or list slicing) receive full credit.
- **Partially Meets Expectations**: Reads both files successfully, but hardcodes specific STR column names rather than dynamically reading the header, failing when tested against different databases (e.g., small vs large).
- **Does Not Meet Expectations**: Fails to open or read either file, throws file I/O exceptions, or fails to store file contents in memory.
- **Feedback Guidance**: Parse STR names dynamically from the CSV header row (e.g., `reader.fieldnames[1:]`) so that your code adapts automatically to any CSV database size.

---

### 3. STR Consecutive Repeat Analysis (`longest_match`)
- **Meets Expectations**: Accurately computes the longest consecutive run of repeats for each STR sequence present in the CSV database within the target DNA sequence, correctly utilizing the provided `longest_match` helper function.
- **Partially Meets Expectations**: Computes STR repeats but misses an STR from the database, or calls the helper function with incorrect arguments resulting in inaccurate repeat counts.
- **Does Not Meet Expectations**: Fails to compute consecutive repeat counts, searches for non-consecutive occurrences, or produces arbitrary counts.
- **Feedback Guidance**: Call `longest_match` for each STR identified in the CSV header against the loaded DNA sequence.

---

### 4. Profile Matching & Data Type Conversion
- **Meets Expectations**: Compares computed STR counts against each individual in the database. Properly converts CSV string values to integers before comparison. Requires that every STR count matches exactly before identifying a person. Valid alternative matching structures (such as nested loops, flag variables, or `all()`) are fully credited.
- **Partially Meets Expectations**: Compares strings directly without integer conversion (causing false negatives on multi-digit numbers), or matches an individual based on only a subset of STRs.
- **Does Not Meet Expectations**: Fails to match profiles accurately, or selects incorrect individuals.
- **Feedback Guidance**: Convert string values from the CSV to integers using `int()` before comparing them to your calculated STR counts, and confirm that all STR counts match.

---

### 5. Result Output Formatting (`<Name>` vs `No match`)
- **Meets Expectations**: Prints the exact name of the matching individual if an exact match across all STRs is found, then halts. If no individual matches all STR counts, prints exactly `No match`. Emits clean output followed by a newline without extraneous debugging text.
- **Partially Meets Expectations**: Finds the correct match or non-match, but output has casing or spacing errors (e.g., `no match`, `Match: Bob`), or prints multiple names instead of stopping after the first match.
- **Does Not Meet Expectations**: Fails to print the matching individual's name, fails to handle non-matches, or emits incorrect outputs.
- **Feedback Guidance**: Print only the matching individual's name (or `No match` if none match) followed by a newline, matching exact capitalization and spelling.
