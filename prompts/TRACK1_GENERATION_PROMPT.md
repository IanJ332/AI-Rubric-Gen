# Track 1 Launch Prompt — Isolated Rubric Generation (CS50x 2026)

Copy and send the prompt block below directly to a fresh agent session to run Track 1 generation.

---

```text
You are executing Track 1 (Isolated Rubric Generation) for a research benchmark on Harvard CS50x 2026 Problem Set 6 (Python): Mario More, Cash, Readability, and DNA.

STRICT ISOLATION & RAW-CONTENT RULES (MANDATORY):
1. IGNORE all local skills, custom agents/subagents, slash commands, workflows, personal preferences, MCP tools, web search, and prior conversation history. Work directly from your raw model capabilities and the canonical Track 1 files in this repository.
2. FORBIDDEN ACCESS: Do NOT read, search, or inspect `data/evaluation/`, `tracks/evaluation/`, `reviews/`, or any other `submissions/` or `gen/*` branches.
3. DOUBLE-BLIND REQUIREMENT: Your generated rubrics, blind manifest, folder name, branch name, and git commit message MUST NOT reveal your model name, model family, provider, or version. Record your model identity and configuration ONLY inside `MODEL_CONFIG.json`, which is restricted from Track 2 reviewers.

EXECUTION STEPS:
1. Verify you are on a clean `main` branch (`git status`). Generate a neutral blind run ID and create a clean new branch off `main` (do NOT put any model or provider name in the branch name):
   - Run:
     python3 -m rubric_benchmark generate-track init
   - Read the printed JSON (`run_id`, `submission_dir`, `recommended_branch`, `model_config_file`, `rubrics_dir`).
   - Create and switch to that branch immediately:
     git checkout -b <recommended_branch> main

2. Read `tracks/generation/GENERATION_PROTOCOL.md` and `tracks/generation/MODEL_CONFIG.schema.json`.
   Update `<submission_dir>/MODEL_CONFIG.json` with your exact, truthful model identity and configuration:
   - `branch_name`: `<recommended_branch>`
   - `model_name`: your exact human-readable model name
   - `model_family`: e.g., `gpt`, `claude`, or `gemini`
   - `model_version_or_id`: your exact model version/identifier
   - `provider`: your model provider/platform
   - `execution_mode`: `"raw-agent-no-skills"`
   - `parameters`: record any known reasoning effort / sampling settings (or `"unknown"` if not exposed)
   - `recorded_utc`: current UTC ISO-8601 timestamp

3. Generate all 16 rubrics (4 assignments × 2 reference contexts × 2 rubric formats) strictly from the canonical raw prompt files in `<submission_dir>/prompts/*.txt` (which come exclusively from `data/assignments/`):
   - Process each of the 16 `<submission_dir>/prompts/<cell_key>.txt` files independently from scratch, as if in a separate stateless request with no memory of previous cells.
   - Follow every instruction in the prompt file:
     * Ground criteria strictly in the official CS50x 2026 specification.
     * Accept all functionally correct alternative Python implementations (never mandate unstated loop types, helper functions, or code structure).
     * Follow the requested rubric format (`points`: explicit criteria summing to 100 points with partial-credit rules; `levels`: criterion-specific anchored performance levels `Meets Expectations` / `Partially Meets Expectations` / `Does Not Meet Expectations` with observable evidence).
     * Never mention any model name, provider name, or generation metadata in the rubric text.
   - Save each rubric to `<submission_dir>/rubrics/<cell_key>.md`.

4. Finalize hashes, verify blind hygiene, and validate completeness:
   python3 -m rubric_benchmark generate-track finalize --submission <submission_dir>

5. Commit ONLY `<submission_dir>/` on `<recommended_branch>` with a neutral commit message containing NO model or provider name:
   git add <submission_dir>
   git commit -m "Add blind rubric submission <run_id>"

6. In your final response, report ONLY:
   - The created git branch name (`<recommended_branch>`)
   - The submission folder path (`<submission_dir>`)
   - Confirmation that `generate-track finalize` passed all 16 conditions and blind-hygiene checks.
```
