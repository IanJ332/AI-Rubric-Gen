# Track 2 — Double-Blind Multi-Dimensional Rubric Evaluation Framework

Track 2 evaluates a Track 1 submission stored on a target git branch (`[branch-name]`) across **five evaluation dimensions** while strictly enforcing **double-blind isolation**.

## Evaluation Dimensions

Every rubric (16 per submission: 4 CS50x 2026 assignments × 2 reference contexts × 2 rubric formats) is evaluated independently across:

1. **Flaw Coverage (0–2 ordinal scale × 5 predefined flaws per assignment = 80 judgments/submission)**
   - Derived metrics: **Mean Flaw Coverage (0.00–2.00)** and **Explicit Coverage Rate** (proportion rated `2`).
2. **Implementation Bias Flag (Boolean + Evidence)**
   - Flags criteria that penalize valid alternative implementations by requiring constructs not mandated by the official CS50x 2026 specification.
3. **Format Adherence (0–2 + Evidence)**
   - Measures compliance with the requested `points` or `levels` structure.
4. **Specification Alignment (0–2 + Evidence)**
   - Measures technical accuracy and faithfulness to the official CS50x 2026 specification.
5. **Actionability & Feedback Clarity (0–2 + Evidence)**
   - Measures whether criteria specify observable grading evidence and clear student-facing feedback.

## Double-Blind Isolation Rules

1. **Ignore all local skills, agents, workflows, custom instructions, and personal preferences.**
2. **NEVER inspect `MODEL_CONFIG.json`**, `git log`, `git show`, `git diff`, or commit history of the target generation branch.
3. Use `stage-blind` to extract **only** the blind rubrics and blind manifest into a local staging folder (`blind_packet/`, gitignored), along with a pre-populated `evaluation_scores_template.json`.
4. Do not access other branches, other submissions, or unblinded analysis outputs during review.

## Quick Start

1. Stage the blind packet from `[branch-name]` (while on clean `main` or a new `review/<review-id>` branch):

```sh
python3 -m rubric_benchmark evaluate-track stage-blind --branch [branch-name]
```

2. Create a clean review branch for your evaluation outputs:

```sh
git checkout -b review/<review_id> main
```

3. Score all 16 rubrics according to [CODING_GUIDE.md](CODING_GUIDE.md), using `data/assignments/<assignment>/specification.txt` and `data/evaluation/<assignment>/flaws.json`, and write the completed JSON to `reviews/<review_id>/evaluation_scores.json` matching [REVIEW_SCHEMA.json](REVIEW_SCHEMA.json).

4. Validate and generate deterministic summary reports:

```sh
python3 -m rubric_benchmark evaluate-track validate-review --scores reviews/<review_id>/evaluation_scores.json
python3 -m rubric_benchmark evaluate-track summarize --scores reviews/<review_id>/evaluation_scores.json
```

5. Commit only the review outputs (note: `blind_packet/` is excluded by `.gitignore`):

```sh
git add reviews/<review_id>/evaluation_scores.json reviews/<review_id>/evaluation_summary.json reviews/<review_id>/evaluation_report.md
git commit -m "Add double-blind evaluation for <review_id>"
```

## Post-Review Commands (Researcher Use Only — Not for Reviewer Agents)

- Compute inter-rater weighted Cohen's kappa between two independent reviews of the same branch:

```sh
python3 -m rubric_benchmark evaluate-track agreement --scores-a reviews/<rev_a>/evaluation_scores.json --scores-b reviews/<rev_b>/evaluation_scores.json
```

- Unblind and compare multiple reviewed submissions after all reviews lock:

```sh
python3 -m rubric_benchmark evaluate-track unblind --scores reviews/*/evaluation_scores.json --output analysis/unblinded_comparison.md --output-json analysis/unblinded_comparison.json
```

See [TRACK2_REVIEWER_PROMPT.md](../../prompts/TRACK2_REVIEWER_PROMPT.md) for the ready-to-paste Reviewer prompt with `[branch-name]`.
