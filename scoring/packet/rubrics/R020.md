# Grading Rubric: CS50x Problem Set 6 — DNA (Levels)

An analytic, level-based grading rubric for evaluating `dna.py`.

---

## Evaluation Criteria

### 1. Command-Line Argument Verification and Error Reporting
- **Meets Expectations**: Enforces that exactly two command-line arguments (the CSV file and the text file) are provided (`len(sys.argv) == 3`). If executed with fewer or more arguments, prints an error message of choice using `print` and gracefully exits.
- **Partially Meets Expectations**: Checks command-line arguments but checks for the wrong count (e.g., checking `len(sys.argv) == 2`), or raises an unhandled `IndexError` when no arguments are provided before checking length.
- **Does Not Meet Expectations**: Does not check command-line arguments, hardcodes filenames, or crashes unconditionally.
- **Feedback Guidance**: Check `if len(sys.argv) != 3:` at the start of your program, print a descriptive usage message with `print()`, and terminate execution.

---

### 2. File Ingestion (CSV Database & DNA Sequence File)
- **Meets Expectations**: Successfully opens and reads the CSV file and the DNA sequence text file into memory. Dynamically extracts the STR names from the header row (excluding the first column, `name`). Any standard file reading mechanism (e.g., `csv.DictReader`, `csv.reader`, `open().read()`) is fully accepted.
- **Partially Meets Expectations**: Reads files but hardcodes specific STR column names instead of dynamically reading the header row from the CSV, preventing the program from working across both small and large databases.
- **Does Not Meet Expectations**: Fails to open or read either file, throws file I/O exceptions, or fails to store file contents in memory.
- **Feedback Guidance**: Ensure STR names are read dynamically from the CSV header row (e.g., using `reader.fieldnames[1:]` with `csv.DictReader`) so the code works for any database schema.

---

### 3. STR Consecutive Repeat Analysis (`longest_match`)
- **Meets Expectations**: Correctly determines the longest consecutive run of repeats for each STR sequence present in the CSV database within the target DNA sequence (e.g., by utilizing the provided `longest_match` helper function). Computes counts for every STR accurately.
- **Partially Meets Expectations**: Computes STR repeats but misses an STR from the database, or applies the repeat-counting logic improperly leading to inaccurate repeat counts.
- **Does Not Meet Expectations**: Fails to compute consecutive repeat counts, searches for non-consecutive occurrences, or produces arbitrary counts.
- **Feedback Guidance**: Call `longest_match` for each STR identified in the CSV header and record the maximum consecutive repeat count.

---

### 4. Profile Matching and Integer Type Conversion
- **Meets Expectations**: Compares the computed STR counts against every individual in the CSV file. Correctly casts string counts from the CSV to integers before comparison. Requires an exact match across ALL STRs for an individual before declaring a match.
- **Partially Meets Expectations**: Performs string comparison instead of integer comparison (leading to false negatives on multi-digit counts like `"10"` vs `"2"`), or matches an individual based on only a subset of STRs rather than requiring an exact match across all STRs.
- **Does Not Meet Expectations**: Fails to compare profiles against the CSV data, or incorrectly identifies mismatched individuals.
- **Feedback Guidance**: Remember that CSV values are read as strings. Cast each individual's STR counts to integers (`int()`) before comparing them to your calculated counts, and ensure every STR matches.

---

### 5. Match Result Output Formatting
- **Meets Expectations**: Prints the exact name of the matching individual if a complete STR match is found. If no individual matches all STR counts, prints exactly `No match`. Emits clean output followed by a newline without extraneous debugging text.
- **Partially Meets Expectations**: Finds the correct match or non-match, but output has casing or spacing errors (e.g., `no match`, `No Match: None`), or fails to stop after printing the first match.
- **Does Not Meet Expectations**: Fails to print the matching individual's name, fails to handle non-matches, or prints multiple conflicting names.
- **Feedback Guidance**: If a match is found, print only the person's name and exit; if the entire database is searched with no match found, print exactly `No match`.
