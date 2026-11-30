"""Track 1: Isolated CS50x 2026 rubric generation framework."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import secrets

from .dataset import load_generation_input
from .matrix import load_matrix

SCHEMA_VERSION = "1.0.0"
PROMPT_VERSION = "track1-cs50x-2026-v1"
BLIND_ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]{2,63}$")
CANARY_EVAL_TOKENS = (
    "flaw_id",
    "mario-more.height",
    "mario-more.growth",
    "mario-more.alignment",
    "mario-more.gap",
    "mario-more.format",
    "cash.negative-reprompt",
    "cash.cents",
    "cash.minimum",
    "cash.remainder",
    "cash.final-line",
    "readability.letters",
    "readability.words",
    "readability.sentences",
    "readability.index",
    "readability.grade-labels",
    "dna.arity",
    "dna.csv-fields",
    "dna.longest-run",
    "dna.exact-profile",
    "dna.no-match",
)
COMMON_MODEL_LEAK_TOKENS = (
    "openai",
    "anthropic",
    "google deepmind",
    "deepmind",
    "chatgpt",
    "claude",
    "gemini",
    "gpt-3",
    "gpt-4",
    "gpt-5",
    "gpt-6",
    "sonnet",
    "opus",
    "haiku",
    "openrouter",
    "kie.ai",
)
PLACEHOLDER_VALUES = {"", "TBD", "UNKNOWN", "<MODEL_NAME>", "<MODEL_FAMILY>", "<MODEL_VERSION>"}

COMMON_GENERATION_INSTRUCTION = """You are a computer science instructor creating a clear, actionable grading rubric for an introductory Python programming assignment from Harvard CS50x 2026 (Problem Set 6).

Requirements for the rubric:
1. Ground every criterion strictly in the official assignment specification provided below.
2. State observable, testable program behaviors or code evidence that a grader can verify, explain how performance affects grading, and include concise student-facing feedback guidance.
3. Require ONLY constraints explicitly stated in the official assignment specification. Accept all functionally correct Python implementations that satisfy the specification (for example, different loop constructs, helper choices, or program structures are valid unless the specification mandates a specific approach).
4. Do NOT mention any AI model name, provider, or generation metadata anywhere in the rubric."""

POINTS_FORMAT_INSTRUCTION = """Requested Rubric Format — Point-Based Analytic Rubric:
- Define explicit grading criteria with maximum points assigned to each criterion summing to 100 points total.
- Specify clear partial-credit or deduction rules per criterion based on observable behavior.
- For each criterion, describe what full credit, partial credit, and zero credit look like, along with brief feedback guidance."""

LEVELS_FORMAT_INSTRUCTION = """Requested Rubric Format — Level-Based Analytic Rubric:
- Define explicit grading criteria without assigning fixed point weights unless structurally necessary.
- For each criterion, specify anchored performance levels: "Meets Expectations", "Partially Meets Expectations", and "Does Not Meet Expectations".
- Describe concrete, observable behavioral evidence distinguishing each performance level, along with brief feedback guidance."""


def build_generation_prompt(
    assignments_dir: Path,
    assignment_id: str,
    *,
    include_reference: bool,
    rubric_format: str,
) -> str:
    """Build a canonical, isolated Track 1 generation prompt from verified CS50x inputs."""
    assignment = load_generation_input(
        assignments_dir, assignment_id, include_reference=include_reference
    )
    if rubric_format == "points":
        format_block = POINTS_FORMAT_INSTRUCTION
    elif rubric_format == "levels":
        format_block = LEVELS_FORMAT_INSTRUCTION
    else:
        raise ValueError(f"Unsupported rubric format: {rubric_format}")

    parts = [
        COMMON_GENERATION_INSTRUCTION,
        format_block,
        "Official Assignment Specification:\n" + assignment.specification.strip(),
    ]
    if assignment.reference is not None:
        parts.append(
            "Example Reference Implementation (ONE valid example only; alternative "
            "implementations that satisfy the official specification must still receive "
            "full credit):\n```python\n" + assignment.reference.rstrip() + "\n```"
        )
    return "\n\n---\n\n".join(parts) + "\n"


def generate_blind_id(prefix: str = "run") -> str:
    """Generate a neutral blind run identifier containing no model information."""
    if not re.fullmatch(r"[a-z0-9]+", prefix):
        raise ValueError("prefix must be lowercase alphanumeric")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    suffix = secrets.token_hex(3)
    return f"{prefix}-{stamp}-{suffix}"


def _extract_non_model_cells(config_path: Path) -> list[dict[str, str]]:
    """Extract the 16 unique (assignment, reference_context, rubric_format) cells."""
    conditions = load_matrix(config_path)
    seen: set[str] = set()
    cells: list[dict[str, str]] = []
    for cond in conditions:
        cell_key = f"{cond.assignment}.{cond.reference_context}.{cond.rubric_format}"
        if cell_key not in seen:
            seen.add(cell_key)
            cells.append(
                {
                    "cell_key": cell_key,
                    "assignment": cond.assignment,
                    "reference_context": cond.reference_context,
                    "rubric_format": cond.rubric_format,
                }
            )
    return cells


def _build_leak_tokens(model_config: dict | None = None) -> list[str]:
    tokens = set(COMMON_MODEL_LEAK_TOKENS)
    if model_config:
        for field in ("model_name", "model_family", "model_version_or_id", "provider"):
            val = model_config.get(field)
            if isinstance(val, str):
                cleaned = val.strip().lower()
                if len(cleaned) >= 3 and cleaned not in {"tbd", "unknown", "other", "none", "api", "cli"}:
                    tokens.add(cleaned)
    return sorted(tokens)


def find_model_leaks(text: str, model_config: dict | None = None) -> list[str]:
    """Return any model or provider identity tokens detected in blind text."""
    lowered = text.lower()
    found: list[str] = []
    for token in _build_leak_tokens(model_config):
        pattern = r"(?<![a-z0-9])" + re.escape(token) + r"(?![a-z0-9])"
        if re.search(pattern, lowered):
            found.append(token)
    return found


def find_eval_leaks(text: str) -> list[str]:
    """Return any evaluation-side flaw identifiers found in generation inputs."""
    lowered = text.lower()
    return [token for token in CANARY_EVAL_TOKENS if token in lowered]


def init_submission(
    *,
    config_path: Path,
    assignments_dir: Path,
    output_root: Path,
    run_id: str | None = None,
    branch_name: str | None = None,
) -> Path:
    """Create a blind Track 1 submission directory with frozen condition prompts."""
    blind_id = run_id or generate_blind_id()
    if not BLIND_ID_PATTERN.fullmatch(blind_id):
        raise ValueError(
            "run_id must be 3-64 lowercase alphanumeric characters or hyphens"
        )
    if find_model_leaks(blind_id):
        raise ValueError(
            "run_id must be blind and must not contain model or provider names"
        )
    if branch_name and find_model_leaks(branch_name):
        raise ValueError(
            "branch_name must be blind and must not contain model or provider names"
        )

    cells = _extract_non_model_cells(config_path)
    submission_dir = output_root / blind_id
    prompts_dir = submission_dir / "prompts"
    rubrics_dir = submission_dir / "rubrics"

    # Build and verify all prompts before writing anything to disk.
    rendered_prompts: list[tuple[dict[str, str], str, str]] = []
    for cell in cells:
        include_ref = cell["reference_context"] == "spec-reference"
        if cell["reference_context"] not in {"spec-only", "spec-reference"}:
            raise ValueError(f"Unsupported reference_context: {cell['reference_context']}")
        prompt_text = build_generation_prompt(
            assignments_dir,
            cell["assignment"],
            include_reference=include_ref,
            rubric_format=cell["rubric_format"],
        )
        eval_leaks = find_eval_leaks(prompt_text)
        if eval_leaks:
            raise ValueError(f"Evaluation token leaked into prompt: {eval_leaks}")
        prompt_hash = sha256(prompt_text.encode("utf-8")).hexdigest()
        rendered_prompts.append((cell, prompt_text, prompt_hash))

    submission_dir.mkdir(parents=True, exist_ok=False)
    prompts_dir.mkdir()
    rubrics_dir.mkdir()

    manifest_conditions = []
    for cell, prompt_text, prompt_hash in rendered_prompts:
        cell_key = cell["cell_key"]
        prompt_rel = f"prompts/{cell_key}.txt"
        rubric_rel = f"rubrics/{cell_key}.md"
        (submission_dir / prompt_rel).write_text(prompt_text, encoding="utf-8")
        manifest_conditions.append(
            {
                "cell_key": cell_key,
                "assignment": cell["assignment"],
                "reference_context": cell["reference_context"],
                "rubric_format": cell["rubric_format"],
                "prompt_file": prompt_rel,
                "prompt_sha256": prompt_hash,
                "rubric_file": rubric_rel,
                "rubric_sha256": None,
                "status": "pending",
            }
        )

    created_utc = datetime.now(timezone.utc).isoformat()
    blind_manifest = {
        "schema_version": SCHEMA_VERSION,
        "track": "generation",
        "course": "Harvard CS50x 2026 Problem Set 6",
        "prompt_version": PROMPT_VERSION,
        "run_id": blind_id,
        "created_utc": created_utc,
        "condition_count": len(manifest_conditions),
        "conditions": manifest_conditions,
    }
    (submission_dir / "manifest_blind.json").write_text(
        json.dumps(blind_manifest, indent=2) + "\n", encoding="utf-8"
    )

    model_config_template = {
        "_notice": "RESTRICTED DOUBLE-BLIND METADATA. Track 2 reviewers must NEVER read this file.",
        "schema_version": SCHEMA_VERSION,
        "run_id": blind_id,
        "branch_name": branch_name or f"gen/{blind_id}",
        "model_name": "TBD",
        "model_family": "TBD",
        "model_version_or_id": "TBD",
        "provider": "TBD",
        "execution_mode": "raw-agent-no-skills",
        "parameters": {
            "reasoning_effort": "unknown",
            "temperature": "unknown",
            "top_p": "unknown",
            "max_tokens": "unknown",
        },
        "recorded_utc": created_utc,
        "notes": "",
    }
    (submission_dir / "MODEL_CONFIG.json").write_text(
        json.dumps(model_config_template, indent=2) + "\n", encoding="utf-8"
    )
    return submission_dir


def finalize_and_validate_submission(
    submission_dir: Path, *, update_manifest: bool = False
) -> dict:
    """Validate completeness, blind hygiene, and restricted model metadata."""
    errors: list[str] = []
    manifest_path = submission_dir / "manifest_blind.json"
    config_path = submission_dir / "MODEL_CONFIG.json"

    if not manifest_path.is_file():
        raise FileNotFoundError(f"Missing manifest_blind.json in {submission_dir}")
    if not config_path.is_file():
        raise FileNotFoundError(f"Missing MODEL_CONFIG.json in {submission_dir}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    model_config = json.loads(config_path.read_text(encoding="utf-8"))

    # Validate restricted model config population.
    required_model_fields = (
        "run_id",
        "branch_name",
        "model_name",
        "model_family",
        "model_version_or_id",
        "provider",
        "execution_mode",
    )
    for field in required_model_fields:
        value = model_config.get(field)
        if not isinstance(value, str) or value.strip().upper() in PLACEHOLDER_VALUES:
            errors.append(f"MODEL_CONFIG.json missing populated field: {field}")

    if model_config.get("run_id") != manifest.get("run_id"):
        errors.append("MODEL_CONFIG.json run_id does not match manifest_blind.json")

    branch_name = str(model_config.get("branch_name", ""))
    if find_model_leaks(submission_dir.name):
        errors.append(f"Submission folder name leaks model identity: {submission_dir.name}")
    if branch_name and find_model_leaks(branch_name):
        errors.append(f"Branch name in MODEL_CONFIG.json leaks model identity: {branch_name}")

    manifest_leaks = find_model_leaks(json.dumps(manifest), model_config)
    if manifest_leaks:
        errors.append(f"manifest_blind.json contains model leak tokens: {manifest_leaks}")

    conditions = manifest.get("conditions", [])
    if len(conditions) != 16:
        errors.append(f"Expected 16 conditions in manifest_blind.json, found {len(conditions)}")

    for entry in conditions:
        cell_key = entry["cell_key"]
        rubric_path = submission_dir / entry["rubric_file"]
        prompt_path = submission_dir / entry["prompt_file"]

        if not prompt_path.is_file():
            errors.append(f"Missing prompt file: {entry['prompt_file']}")
        else:
            actual_prompt_hash = sha256(prompt_path.read_bytes()).hexdigest()
            if actual_prompt_hash != entry.get("prompt_sha256"):
                errors.append(f"Prompt SHA-256 mismatch for {cell_key}")

        if not rubric_path.is_file():
            errors.append(f"Missing rubric file: {entry['rubric_file']}")
            continue

        rubric_text = rubric_path.read_text(encoding="utf-8")
        if len(rubric_text.strip()) < 80:
            errors.append(f"Rubric file is empty or too short (<80 chars): {entry['rubric_file']}")

        rubric_leaks = find_model_leaks(rubric_text, model_config)
        if rubric_leaks:
            errors.append(f"Rubric {cell_key} leaks model tokens: {rubric_leaks}")

        actual_rubric_hash = sha256(rubric_path.read_bytes()).hexdigest()
        if update_manifest:
            entry["rubric_sha256"] = actual_rubric_hash
            entry["status"] = "completed"
        else:
            if entry.get("status") != "completed":
                errors.append(f"Condition {cell_key} status is '{entry.get('status')}', expected 'completed'")
            if entry.get("rubric_sha256") != actual_rubric_hash:
                errors.append(f"Rubric SHA-256 mismatch for {cell_key}; run finalize first")

    if update_manifest and not errors:
        manifest["finalized_utc"] = datetime.now(timezone.utc).isoformat()
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    return {
        "valid": len(errors) == 0,
        "run_id": manifest.get("run_id"),
        "condition_count": len(conditions),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Track 1: CS50x 2026 isolated rubric generation tools"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    init_cmd = sub.add_parser("init", help="Initialize a blind generation submission folder")
    init_cmd.add_argument("--config", type=Path, default=Path("config/experiment.toml"))
    init_cmd.add_argument("--assignments", type=Path, default=Path("data/assignments"))
    init_cmd.add_argument("--output-root", type=Path, default=Path("submissions"))
    init_cmd.add_argument("--run-id", type=str, default=None)
    init_cmd.add_argument("--branch-name", type=str, default=None)

    fin_cmd = sub.add_parser("finalize", help="Hash rubrics, update blind manifest, and validate")
    fin_cmd.add_argument("--submission", required=True, type=Path)

    val_cmd = sub.add_parser("validate", help="Validate a finalized blind submission")
    val_cmd.add_argument("--submission", required=True, type=Path)

    args = parser.parse_args(argv)

    if args.command == "init":
        submission_dir = init_submission(
            config_path=args.config,
            assignments_dir=args.assignments,
            output_root=args.output_root,
            run_id=args.run_id,
            branch_name=args.branch_name,
        )
        print(
            json.dumps(
                {
                    "run_id": submission_dir.name,
                    "submission_dir": str(submission_dir),
                    "recommended_branch": f"gen/{submission_dir.name}",
                    "model_config_file": str(submission_dir / "MODEL_CONFIG.json"),
                    "rubrics_dir": str(submission_dir / "rubrics"),
                },
                indent=2,
            )
        )
    elif args.command == "finalize":
        report = finalize_and_validate_submission(args.submission, update_manifest=True)
        print(json.dumps(report, indent=2))
        if not report["valid"]:
            raise SystemExit(1)
    elif args.command == "validate":
        report = finalize_and_validate_submission(args.submission, update_manifest=False)
        print(json.dumps(report, indent=2))
        if not report["valid"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
