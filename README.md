# AI-Rubric-Gen

Research benchmark evaluating the flaw coverage, fairness, and quality of AI-generated grading rubrics for **Harvard CS50x 2026 Problem Set 6 (Python)**: **Mario (More Comfortable)**, **Cash**, **Readability**, and **DNA**.

`main` provides two ready-to-launch, strictly isolated, double-blind English frameworks:

- **Track 1 — Rubric Generation ([tracks/generation/README.md](tracks/generation/README.md)):** Generates rubrics across all 16 CS50x 2026 conditions (`4 assignments × 2 reference contexts × 2 rubric formats`) from raw assignment inputs onto a clean blind branch (`gen/<run_id>`), recording exact model metadata exclusively inside a restricted `MODEL_CONFIG.json`.
- **Track 2 — Multi-Dimensional Evaluation ([tracks/evaluation/README.md](tracks/evaluation/README.md)):** Evaluates any Track 1 branch (`[branch-name]`) under double-blind isolation (never accessing `MODEL_CONFIG.json` or commit history) across five dimensions: Flaw Coverage (`0–2`), Implementation Bias (`true/false`), Format Adherence (`0–2`), Specification Alignment (`0–2`), and Actionability & Feedback Clarity (`0–2`).

## Quick Start: Launch Prompts

- **Track 1 (Generation) Prompt:** [prompts/TRACK1_GENERATION_PROMPT.md](prompts/TRACK1_GENERATION_PROMPT.md)
- **Track 2 (Reviewer) Prompt (with `[branch-name]` placeholder):** [prompts/TRACK2_REVIEWER_PROMPT.md](prompts/TRACK2_REVIEWER_PROMPT.md)

## Quick Start: CLI Commands

Both tracks use pure Python 3.13+ standard library modules (`python3 -m rubric_benchmark ...`):

```sh
# Enumerate the full 48-cell experimental matrix
python3 -m rubric_benchmark matrix --config config/experiment.toml

# Track 1: Initialize and finalize a blind generation submission
python3 -m rubric_benchmark generate-track init
python3 -m rubric_benchmark generate-track finalize --submission submissions/<run_id>

# Track 2: Stage blind rubrics from a branch, validate scores, and summarize
python3 -m rubric_benchmark evaluate-track stage-blind --branch <branch-name>
python3 -m rubric_benchmark evaluate-track validate-review --scores reviews/<review_id>/evaluation_scores.json
python3 -m rubric_benchmark evaluate-track summarize --scores reviews/<review_id>/evaluation_scores.json

# Post-review researcher tools (only after all blind reviews lock)
python3 -m rubric_benchmark evaluate-track agreement --scores-a <rev_a.json> --scores-b <rev_b.json>
python3 -m rubric_benchmark evaluate-track unblind --scores reviews/*/evaluation_scores.json --output analysis/unblinded_comparison.md
```

## Legacy / Direct API Runner

For headless API-based development runs, `python -m rubric_benchmark.luna_run --output runs/luna-high-01` remains available (requires `OPENAI_API_KEY`; see [docs/GENERATION_ISOLATION.md](docs/GENERATION_ISOLATION.md)).

## Local Verification

```sh
python3 -m pip install -e '.[test]'
python3 -m pytest -q
```

## Documentation

- [Track 1 Generation Guide](tracks/generation/README.md) · [Track 1 Protocol](tracks/generation/GENERATION_PROTOCOL.md)
- [Track 2 Evaluation Guide](tracks/evaluation/README.md) · [Track 2 Coding Guide](tracks/evaluation/CODING_GUIDE.md)
- [Implementation Plan](docs/IMPLEMENTATION_PLAN.md) · [Remaining Assignments Plan](docs/CS50X_REMAINING_ASSIGNMENTS_PLAN.md) · [Validation Report](docs/VALIDATION_REPORT.md) · [Requirements Traceability](docs/REQUIREMENTS_TRACEABILITY.md)
