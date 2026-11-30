# Grading Rubric: CS50x Problem Set 6 — DNA (Reference-Informed Points)

A 100-point analytic grading rubric for evaluating `dna.py`.

---

## Rubric Breakdown Summary

| Criterion | Max Points |
| :--- | :--- |
| 1. Command-Line Argument Verification and Error Handling | 15 |
| 2. File Ingestion and Dynamic STR Extraction | 20 |
| 3. STR Consecutive Repeat Analysis | 25 |
| 4. Profile Matching and Integer Type Conversion | 25 |
| 5. Output Formatting (`<Name>` and `No match`) | 15 |
| **Total** | **100** |

---

## Detailed Grading Criteria

### 1. Command-Line Argument Verification and Error Handling (15 Points)
Evaluates whether the program verifies that exactly two file arguments are provided on the command line.
- **Full Credit (15 pts)**: Verifies that `len(sys.argv) == 3`. If fewer or more arguments are passed, prints an error message using `print` and halts execution cleanly without unhandled exceptions.
- **Partial Credit (5 pts)**: Attempts argument validation but checks for the wrong count (e.g., checking `len(sys.argv) == 2`), or raises an unhandled `IndexError` when executed with no arguments.
- **Zero Credit (0 pts)**: Does not check command-line arguments, hardcodes file paths, or crashes unconditionally.
- **Feedback Guidance**: Check `if len(sys.argv) != 3:` before accessing `sys.argv[1]` or `sys.argv[2]`. Print an informative error message and return/exit if invalid.

---

### 2. File Ingestion and Dynamic STR Extraction (20 Points)
Evaluates the reading of the CSV database and DNA sequence text file into memory, including dynamic STR extraction.
- **Full Credit (20 pts)**: Successfully opens and reads both files. Dynamically extracts STR names from the CSV header row (excluding `name`), ensuring full compatibility with both small and large databases. Alternative valid approaches (such as `csv.reader` vs `csv.DictReader`, standard loops, or manual slicing) receive full credit.
- **Partial Credit (10 pts)**: Successfully reads both files, but hardcodes specific STR sequences rather than parsing them dynamically from the CSV header row (-10 pts).
- **Zero Credit (0 pts)**: Fails to open or read files, or encounters unhandled file I/O exceptions.
- **Feedback Guidance**: Dynamically parse STR names from the header row of the CSV (e.g., using `reader.fieldnames[1:]` with `csv.DictReader`) to support any database size.

---

### 3. STR Consecutive Repeat Analysis (25 Points)
Evaluates whether the program accurately calculates the maximum consecutive repeat count for each STR within the sequence.
- **Full Credit (25 pts)**: Correctly calls the `longest_match` helper function (or equivalent valid consecutive repeat logic) for every STR present in the CSV database and accurately records the maximum runs.
- **Partial Credit (10 pts)**: Implements repeat counting but misses an STR from the database, or calls the helper function with incorrect arguments resulting in inaccurate counts (-15 pts).
- **Zero Credit (0 pts)**: Does not compute consecutive repeats, searches for total occurrences rather than consecutive runs, or generates arbitrary numbers.
- **Feedback Guidance**: Ensure `longest_match` is called for every STR against the full DNA sequence string.

---

### 4. Profile Matching and Integer Type Conversion (25 Points)
Evaluates whether the computed STR counts are compared accurately against each person in the CSV database.
- **Full Credit (25 pts)**: Iterates through each individual in the database, converts string values from the CSV to integers, and checks for an exact match across ALL STR counts. Any functionally valid comparison structure (e.g., list comprehensions with `all()`, nested loops, or flag variables) receives full credit regardless of whether it mirrors the reference implementation.
- **Partial Credit (10 pts)**:
  - Performs direct string comparison without integer conversion (e.g., `"10"` vs `"2"`), producing type-mismatch false negatives (-15 pts).
  - OR declares a match when only some (not all) STR counts match (-15 pts).
- **Zero Credit (0 pts)**: Fails to compare profiles against database entries or employs broken matching logic that consistently fails to find valid matches.
- **Feedback Guidance**: Convert CSV numerical fields to integers with `int()` before comparing them against your calculated STR totals, and ensure all STR counts match before identifying an individual.

---

### 5. Output Formatting (`<Name>` and `No match`) (15 Points)
Evaluates whether the program outputs the result conforming to the specification.
- **Full Credit (15 pts)**: If an individual matches all STR counts, prints their exact name followed by a newline and terminates. If no individual matches, prints exactly `No match` followed by a newline.
- **Partial Credit (5 pts)**: Identifies the match correctly but includes extra debugging text, has casing/spacing defects (e.g., `no match`, `Match: Bob`), or prints multiple names instead of stopping after the first match.
- **Zero Credit (0 pts)**: Fails to print the matching name, fails to handle the `No match` case, or emits empty output.
- **Feedback Guidance**: Print only the matching individual's name (e.g., `print(person['name'])`) or `print("No match")` when no match is found. Ensure exact capitalization and spacing.
