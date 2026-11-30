# Track 1 Generation Protocol & Isolation Rules

## 1. Raw-Content Isolation Policy

Every rubric generation run must reflect the model's raw capability on canonical CS50x 2026 assignment materials without assistance from local agent tooling or evaluation data:

1. **Ignore local skills, agents, workflows, custom instructions, and personal preferences.** Do not load or consult any `SKILL.md`, subagent, MCP tool, web search, or user profile.
2. **Forbidden paths during Track 1:**
   - `data/evaluation/` (frozen flaw checklists, mutation results)
   - `tracks/evaluation/` (coding guides, scoring rubrics)
   - `reviews/` or any other `submissions/` / `gen/*` branches
3. **Independent per-condition generation:** Generate each of the 16 conditions (`<assignment>.<reference_context>.<rubric_format>`) independently from scratch as if in a stateless single-turn call. Do not reuse criteria written for `spec-reference` when generating `spec-only`, and do not carry over model-specific notes across rubrics.

## 2. Double-Blind Naming & Metadata Separation

To support double-blind Track 2 evaluation:

1. **Neutral Identifiers Only:** The branch name (`gen/<run_id>`), folder name (`submissions/<run_id>/`), commit message, `manifest_blind.json`, and all 16 rubric `.md` files must contain **zero** model names, model families, provider names, or version strings.
2. **Restricted `MODEL_CONFIG.json`:** Record exact model provenance (`model_name`, `model_family`, `model_version_or_id`, `provider`, `execution_mode`, `parameters`, `recorded_utc`) **only** inside `submissions/<run_id>/MODEL_CONFIG.json`.
3. **Automated Leak Verification:** `python3 -m rubric_benchmark generate-track finalize --submission submissions/<run_id>` scans all blind files (`manifest_blind.json`, `rubrics/*.md`, folder name, branch name) for model/provider tokens and verifies SHA-256 integrity before committing.

## 3. Fairness & Alternative-Implementation Guardrail

In both `spec-only` and `spec-reference` conditions:

- Require only constraints explicitly mandated by the official CS50x 2026 specification.
- Accept all functionally correct Python implementations (e.g., `for` vs `while` loops, `divmod` vs subtraction/modulo, regex vs character-range checks, `csv.reader` vs `csv.DictReader`).
- Treat any `reference.py` shown under `spec-reference` strictly as **one valid example**, never as the only permitted code structure or variable naming scheme.
