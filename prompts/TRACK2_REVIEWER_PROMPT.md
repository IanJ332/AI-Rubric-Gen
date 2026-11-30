# Track 2 Launch Prompt — Double-Blind Multi-Dimensional Reviewer

Replace `[branch-name]` with the target Track 1 generation branch (for example, `gen/run-20261129-a1b2c3`) and send the prompt block below to a fresh agent session.

---

```text
You are executing Track 2 (Double-Blind Multi-Dimensional Rubric Evaluation) for a research benchmark on Harvard CS50x 2026 Problem Set 6 (Python): Mario More, Cash, Readability, and DNA.

Target branch to evaluate: [branch-name]

STRICT ISOLATION & DOUBLE-BLIND RULES (MANDATORY):
1. IGNORE all local skills, custom agents/subagents, slash commands, workflows, personal preferences, MCP tools, web search, and prior conversation history. Work directly from your raw model capabilities and Track 2 repository files.
2. DOUBLE-BLIND ISOLATION (CRITICAL):
   - NEVER read, open, search, or inspect `MODEL_CONFIG.json` on `[branch-name]` or anywhere else.
   - NEVER run `git log`, `git show`, `git diff`, or inspect commit messages/author metadata on `[branch-name]`.
   - NEVER inspect other `gen/*` branches, other `submissions/`, other `reviews/`, or `analysis/`.
   - Access `[branch-name]` ONLY through the Track 2 blind-staging CLI command below, which extracts strictly anonymized rubrics.
3. Evaluate strictly against the official CS50x 2026 specifications (`data/assignments/<assignment>/specification.txt`), the frozen evaluation flaws (`data/evaluation/<assignment>/flaws.json`), and `tracks/evaluation/CODING_GUIDE.md`. Do NOT treat `data/assignments/<assignment>/reference.py` as the only valid solution.

EXECUTION STEPS:
1. Ensure you start from a clean `main` branch (`git status`). Stage the blind evaluation packet from `[branch-name]`:
   python3 -m rubric_benchmark evaluate-track stage-blind --branch [branch-name]
   Read the printed JSON (`review_id`, `review_dir`, `recommended_branch`, `rubrics_dir`, `scores_template`).

2. Create and switch to a clean review branch off `main`:
   git checkout -b <recommended_branch> main

3. Read:
   - `tracks/evaluation/CODING_GUIDE.md`
   - `tracks/evaluation/REVIEW_SCHEMA.json`
   - For each assignment (`mario-more`, `cash`, `readability`, `dna`):
     * `data/assignments/<assignment>/specification.txt`
     * `data/evaluation/<assignment>/flaws.json`

4. Copy `<scores_template>` (`<review_dir>/evaluation_scores_template.json`) to `<review_dir>/evaluation_scores.json`.
   Update `reviewer_metadata` (`reviewer_model_name`, `reviewer_execution_mode: "raw-agent-no-skills"`, `reviewed_utc`).

5. Independently evaluate every one of the 16 blind rubrics in `<rubrics_dir>` (`<cell_key>.md`) across all 5 dimensions defined in `tracks/evaluation/CODING_GUIDE.md`:
   - Dimension A (`flaw_scores`): Score each of the 5 assignment flaws as `0` (absent), `1` (broad/indirect), or `2` (explicit/actionable), with verbatim rubric evidence or an explanation of absence.
   - Dimension B (`implementation_bias_flag` + `implementation_bias_evidence`): Boolean `true` if any criterion mandates an implementation choice not required by `specification.txt` (e.g., specific loop type, `divmod`, regex, `DictReader`, variable names), else `false`.
   - Dimension C (`format_adherence_score` + `format_adherence_evidence`): `0`, `1`, or `2` against the requested `points` or `levels` format.
   - Dimension D (`spec_alignment_score` + `spec_alignment_evidence`): `0`, `1`, or `2` for technical accuracy against CS50x 2026 `specification.txt`.
   - Dimension E (`clarity_score` + `clarity_evidence`): `0`, `1`, or `2` for observable grading evidence and student-facing feedback clarity.

6. Validate the completed scores and generate deterministic summary reports:
   python3 -m rubric_benchmark evaluate-track validate-review --scores <review_dir>/evaluation_scores.json
   python3 -m rubric_benchmark evaluate-track summarize --scores <review_dir>/evaluation_scores.json

7. Commit ONLY the evaluation outputs on `<recommended_branch>` (keep `blind_packet/` untracked/ignored):
   git add <review_dir>/evaluation_scores.json <review_dir>/evaluation_summary.json <review_dir>/evaluation_report.md
   git commit -m "Add double-blind evaluation <review_id>"

8. In your final response, report:
   - The review branch name (`<recommended_branch>`) and `<review_dir>`
   - Confirmation that `validate-review` passed
   - The overall multi-dimensional summary table and key diagnostic findings (omitted flaws, vague criteria, implementation bias examples, and format/spec issues).
```
