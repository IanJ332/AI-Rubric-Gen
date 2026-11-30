# Track 1 — Isolated Rubric Generation Framework (CS50x 2026)

Track 1 generates grading rubrics for **Harvard CS50x 2026 Problem Set 6 (Python)** across 16 experimental conditions (`4 assignments × 2 reference contexts × 2 rubric formats`) under strict isolation and double-blind hygiene.

## Experimental Scope

- **Assignments (4):** `mario-more`, `cash`, `readability`, `dna`
- **Reference Contexts (2):**
  - `spec-only`: Official CS50x 2026 assignment specification only (`data/assignments/<assignment>/specification.txt`)
  - `spec-reference`: Official specification + one vetted reference implementation (`data/assignments/<assignment>/reference.py`)
- **Rubric Formats (2):**
  - `points`: Point-based analytic rubric (criteria summing to 100 points, partial credit, observable evidence, feedback guidance)
  - `levels`: Level-based analytic rubric (`Meets Expectations` / `Partially Meets Expectations` / `Does Not Meet Expectations` per criterion)

## Quick Start

1. Start from a clean `main` checkout and create a **blind** generation branch (no model or provider name in the branch name):

```sh
git checkout -b gen/run-$(date -u +%Y%m%d)-$(openssl rand -hex 3) main
```

2. Initialize a blind submission folder (automatically creates a neutral `run_id`, writes the 16 canonical condition prompts, `manifest_blind.json`, and `MODEL_CONFIG.json`):

```sh
python3 -m rubric_benchmark generate-track init --branch-name "$(git branch --show-current)"
```

3. Populate `submissions/<run_id>/MODEL_CONFIG.json` with your exact model identity and parameters (`model_name`, `model_family`, `model_version_or_id`, `provider`, `execution_mode`, `parameters`). **This file is strictly restricted and must NEVER be read by Track 2 reviewers.**

4. Generate each of the 16 rubrics independently from scratch using ONLY `submissions/<run_id>/prompts/<cell_key>.txt` (derived exclusively from `data/assignments/`), saving each output to:

```text
submissions/<run_id>/rubrics/<assignment>.<reference_context>.<rubric_format>.md
```

5. Finalize hashes and validate blind hygiene:

```sh
python3 -m rubric_benchmark generate-track finalize --submission submissions/<run_id>
```

6. Commit `submissions/<run_id>/` to your `gen/<run_id>` branch using a neutral commit message containing **no model or provider name**:

```sh
git add submissions/<run_id>
git commit -m "Add blind rubric submission <run_id>"
```

See [GENERATION_PROTOCOL.md](GENERATION_PROTOCOL.md) for strict isolation and double-blind rules, and [TRACK1_GENERATION_PROMPT.md](../../prompts/TRACK1_GENERATION_PROMPT.md) for the ready-to-paste agent launch prompt.
