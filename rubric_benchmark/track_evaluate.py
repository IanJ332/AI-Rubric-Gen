"""Track 2: Double-blind, multi-dimensional evaluation framework for CS50x rubrics."""

from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import secrets
import subprocess

from .track_generate import find_model_leaks

SCHEMA_VERSION = "1.0.0"
ASSIGNMENTS = ("mario-more", "cash", "readability", "dna")
REFERENCE_CONTEXTS = ("spec-only", "spec-reference")
RUBRIC_FORMATS = ("points", "levels")
FORBIDDEN_GENERATOR_KEYS = {
    "model_config",
    "generator_model",
    "generator_model_name",
    "generator_model_family",
    "generator_provider",
}


def generate_review_id(prefix: str = "review") -> str:
    """Generate a neutral review identifier."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    suffix = secrets.token_hex(3)
    return f"{prefix}-{stamp}-{suffix}"


def _run_git(args: list[str], cwd: Path) -> str:
    proc = subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {proc.stderr.strip()}")
    return proc.stdout


def _load_expected_flaws(eval_dir: Path) -> dict[str, list[dict]]:
    """Load the 5 frozen flaw definitions for each of the 4 CS50x assignments."""
    by_assignment: dict[str, list[dict]] = {}
    for assignment in ASSIGNMENTS:
        flaws_path = eval_dir / assignment / "flaws.json"
        data = json.loads(flaws_path.read_text(encoding="utf-8"))
        flaws = data.get("flaws", [])
        if len(flaws) != 5:
            raise ValueError(f"Expected 5 flaws for {assignment}, found {len(flaws)}")
        by_assignment[assignment] = flaws
    return by_assignment


def _locate_submission_on_branch(branch_name: str, repo_root: Path) -> tuple[str, str]:
    """Locate submissions/<run_id>/manifest_blind.json on branch without reading MODEL_CONFIG.json."""
    tree_output = _run_git(["ls-tree", "-r", "--name-only", branch_name], cwd=repo_root)
    manifests = [
        line.strip()
        for line in tree_output.splitlines()
        if re.fullmatch(r"submissions/[^/]+/manifest_blind\.json", line.strip())
    ]
    if len(manifests) != 1:
        raise ValueError(
            f"Expected exactly 1 submissions/<run_id>/manifest_blind.json on branch "
            f"'{branch_name}', found {len(manifests)}: {manifests}"
        )
    manifest_git_path = manifests[0]
    run_id = manifest_git_path.split("/")[1]
    return run_id, manifest_git_path


def stage_blind_packet(
    *,
    branch_name: str,
    eval_dir: Path = Path("data/evaluation"),
    output_root: Path = Path("reviews"),
    review_id: str | None = None,
    repo_root: Path = Path("."),
) -> Path:
    """Stage ONLY blind rubrics and manifest from a target branch for double-blind review."""
    rid = review_id or generate_review_id()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,63}", rid):
        raise ValueError("review_id must be 3-64 lowercase alphanumeric chars or hyphens")

    run_id, manifest_git_path = _locate_submission_on_branch(branch_name, repo_root)
    manifest_raw = _run_git(["show", f"{branch_name}:{manifest_git_path}"], cwd=repo_root)
    manifest = json.loads(manifest_raw)

    if manifest.get("run_id") != run_id:
        raise ValueError("manifest_blind.json run_id does not match folder name")

    flaws_by_assignment = _load_expected_flaws(eval_dir)

    review_dir = output_root / rid
    packet_dir = review_dir / "blind_packet"
    rubrics_dir = packet_dir / "rubrics"
    rubrics_dir.mkdir(parents=True, exist_ok=False)

    # Save blind manifest (without touching MODEL_CONFIG.json).
    (packet_dir / "manifest_blind.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )

    leak_warnings: list[dict] = []
    template_evaluations: list[dict] = []

    for entry in manifest.get("conditions", []):
        cell_key = entry["cell_key"]
        assignment = entry["assignment"]
        rubric_rel = entry["rubric_file"]
        if "model_config" in rubric_rel.lower():
            raise ValueError(f"Refusing to stage restricted path: {rubric_rel}")

        git_rubric_path = f"submissions/{run_id}/{rubric_rel}"
        rubric_text = _run_git(["show", f"{branch_name}:{git_rubric_path}"], cwd=repo_root)

        dest_rubric_path = rubrics_dir / f"{cell_key}.md"
        dest_rubric_path.write_text(rubric_text, encoding="utf-8")
        actual_sha = sha256(dest_rubric_path.read_bytes()).hexdigest()

        leaks = find_model_leaks(rubric_text)
        if leaks:
            leak_warnings.append({"cell_key": cell_key, "tokens": leaks})

        flaws = flaws_by_assignment[assignment]
        template_evaluations.append(
            {
                "cell_key": cell_key,
                "assignment": assignment,
                "reference_context": entry["reference_context"],
                "rubric_format": entry["rubric_format"],
                "rubric_file": f"blind_packet/rubrics/{cell_key}.md",
                "rubric_sha256": actual_sha,
                "flaw_scores": [
                    {
                        "flaw_id": flaw["flaw_id"],
                        "requirement_id": flaw["requirement_id"],
                        "score": None,
                        "evidence": "",
                    }
                    for flaw in flaws
                ],
                "implementation_bias_flag": None,
                "implementation_bias_evidence": "",
                "format_adherence_score": None,
                "format_adherence_evidence": "",
                "spec_alignment_score": None,
                "spec_alignment_evidence": "",
                "clarity_score": None,
                "clarity_evidence": "",
                "notes": "",
            }
        )

    staged_utc = datetime.now(timezone.utc).isoformat()
    packet_info = {
        "schema_version": SCHEMA_VERSION,
        "review_id": rid,
        "source_branch": branch_name,
        "run_id": run_id,
        "staged_utc": staged_utc,
        "condition_count": len(template_evaluations),
        "leak_warnings": leak_warnings,
    }
    (packet_dir / "packet_info.json").write_text(
        json.dumps(packet_info, indent=2) + "\n", encoding="utf-8"
    )

    scores_template = {
        "schema_version": SCHEMA_VERSION,
        "track": "evaluation",
        "review_id": rid,
        "source_branch": branch_name,
        "run_id": run_id,
        "reviewer_metadata": {
            "reviewer_model_name": "TBD",
            "reviewer_execution_mode": "raw-agent-no-skills",
            "reviewed_utc": staged_utc,
        },
        "evaluations": template_evaluations,
    }
    (review_dir / "evaluation_scores_template.json").write_text(
        json.dumps(scores_template, indent=2) + "\n", encoding="utf-8"
    )
    return review_dir


def _is_strict_score(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value in (0, 1, 2)


def validate_review(
    scores_path: Path, *, eval_dir: Path = Path("data/evaluation")
) -> dict:
    """Validate completeness and schema compliance of an evaluation_scores.json file."""
    data = json.loads(scores_path.read_text(encoding="utf-8"))
    errors: list[str] = []

    for forbidden in FORBIDDEN_GENERATOR_KEYS:
        if forbidden in data:
            errors.append(f"Forbidden generator identity key present: {forbidden}")

    for req_field in ("review_id", "source_branch", "run_id"):
        val = data.get(req_field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"Missing or empty top-level field: {req_field}")

    reviewer_meta = data.get("reviewer_metadata", {})
    reviewer_model = str(reviewer_meta.get("reviewer_model_name", "")).strip()
    if not reviewer_model or reviewer_model.upper() in {"TBD", "UNKNOWN"}:
        errors.append("reviewer_metadata.reviewer_model_name must be populated")

    flaws_by_assignment = _load_expected_flaws(eval_dir)
    expected_cells = {
        f"{a}.{c}.{f}"
        for a in ASSIGNMENTS
        for c in REFERENCE_CONTEXTS
        for f in RUBRIC_FORMATS
    }

    evaluations = data.get("evaluations", [])
    if not isinstance(evaluations, list):
        errors.append("evaluations must be a list")
        return {"valid": False, "errors": errors}

    seen_cells: set[str] = set()
    for item in evaluations:
        cell_key = item.get("cell_key", "<unknown>")
        if cell_key in seen_cells:
            errors.append(f"Duplicate evaluation cell_key: {cell_key}")
            continue
        seen_cells.add(cell_key)

        assignment = item.get("assignment")
        if assignment not in flaws_by_assignment:
            errors.append(f"Invalid assignment '{assignment}' in {cell_key}")
            continue

        expected_flaw_ids = [f["flaw_id"] for f in flaws_by_assignment[assignment]]
        flaw_scores = item.get("flaw_scores", [])
        actual_flaw_ids = [fs.get("flaw_id") for fs in flaw_scores]
        if set(actual_flaw_ids) != set(expected_flaw_ids) or len(actual_flaw_ids) != 5:
            errors.append(
                f"{cell_key}: flaw_scores must contain exact 5 flaws {expected_flaw_ids}"
            )
        for fs in flaw_scores:
            fid = fs.get("flaw_id", "?")
            if not _is_strict_score(fs.get("score")):
                errors.append(f"{cell_key}/{fid}: score must be integer 0, 1, or 2")
            ev = fs.get("evidence")
            if not isinstance(ev, str) or not ev.strip():
                errors.append(f"{cell_key}/{fid}: non-empty evidence is required")

        bias_flag = item.get("implementation_bias_flag")
        if not isinstance(bias_flag, bool):
            errors.append(f"{cell_key}: implementation_bias_flag must be boolean")
        bias_ev = item.get("implementation_bias_evidence")
        if not isinstance(bias_ev, str) or not bias_ev.strip():
            errors.append(f"{cell_key}: non-empty implementation_bias_evidence is required")

        for dim in ("format_adherence", "spec_alignment", "clarity"):
            if not _is_strict_score(item.get(f"{dim}_score")):
                errors.append(f"{cell_key}: {dim}_score must be integer 0, 1, or 2")
            dim_ev = item.get(f"{dim}_evidence")
            if not isinstance(dim_ev, str) or not dim_ev.strip():
                errors.append(f"{cell_key}: non-empty {dim}_evidence is required")

    missing_cells = sorted(expected_cells - seen_cells)
    extra_cells = sorted(seen_cells - expected_cells)
    if missing_cells:
        errors.append(f"Missing evaluation cells ({len(missing_cells)}): {missing_cells}")
    if extra_cells:
        errors.append(f"Unexpected evaluation cells ({len(extra_cells)}): {extra_cells}")

    return {
        "valid": len(errors) == 0,
        "review_id": data.get("review_id"),
        "source_branch": data.get("source_branch"),
        "run_id": data.get("run_id"),
        "evaluated_cells": len(evaluations),
        "errors": errors,
    }


def _aggregate_group(rows: list[dict]) -> dict:
    n = len(rows)
    if n == 0:
        return {}
    return {
        "n_rubrics": n,
        "mean_flaw_coverage": round(sum(r["mean_flaw_coverage"] for r in rows) / n, 4),
        "explicit_coverage_rate": round(
            sum(r["explicit_coverage_rate"] for r in rows) / n, 4
        ),
        "implementation_bias_rate": round(
            sum(1 for r in rows if r["implementation_bias_flag"]) / n, 4
        ),
        "mean_format_adherence": round(
            sum(r["format_adherence_score"] for r in rows) / n, 4
        ),
        "mean_spec_alignment": round(
            sum(r["spec_alignment_score"] for r in rows) / n, 4
        ),
        "mean_clarity": round(sum(r["clarity_score"] for r in rows) / n, 4),
    }


def summarize_review(
    scores_path: Path,
    *,
    eval_dir: Path = Path("data/evaluation"),
    output_md: Path | None = None,
    output_json: Path | None = None,
) -> dict:
    """Compute deterministic multi-dimensional summary metrics and optional report."""
    validation = validate_review(scores_path, eval_dir=eval_dir)
    if not validation["valid"]:
        raise ValueError(f"Invalid review scores: {validation['errors']}")

    data = json.loads(scores_path.read_text(encoding="utf-8"))
    per_rubric: list[dict] = []
    flaw_buckets: dict[str, list[int]] = defaultdict(list)

    for item in data["evaluations"]:
        scores = [fs["score"] for fs in item["flaw_scores"]]
        mean_cov = sum(scores) / len(scores)
        explicit_rate = sum(1 for s in scores if s == 2) / len(scores)
        for fs in item["flaw_scores"]:
            flaw_buckets[fs["flaw_id"]].append(fs["score"])
        per_rubric.append(
            {
                "cell_key": item["cell_key"],
                "assignment": item["assignment"],
                "reference_context": item["reference_context"],
                "rubric_format": item["rubric_format"],
                "mean_flaw_coverage": round(mean_cov, 4),
                "explicit_coverage_rate": round(explicit_rate, 4),
                "implementation_bias_flag": item["implementation_bias_flag"],
                "format_adherence_score": item["format_adherence_score"],
                "spec_alignment_score": item["spec_alignment_score"],
                "clarity_score": item["clarity_score"],
            }
        )

    def group_by(key: str, order: tuple[str, ...]) -> dict[str, dict]:
        return {
            level: _aggregate_group([r for r in per_rubric if r[key] == level])
            for level in order
        }

    per_flaw = {}
    for flaw_id in sorted(flaw_buckets):
        vals = flaw_buckets[flaw_id]
        per_flaw[flaw_id] = {
            "n": len(vals),
            "mean_score": round(sum(vals) / len(vals), 4),
            "count_0": sum(1 for v in vals if v == 0),
            "count_1": sum(1 for v in vals if v == 1),
            "count_2": sum(1 for v in vals if v == 2),
        }

    summary = {
        "schema_version": SCHEMA_VERSION,
        "review_id": data["review_id"],
        "source_branch": data["source_branch"],
        "run_id": data["run_id"],
        "reviewer_metadata": data["reviewer_metadata"],
        "overall": _aggregate_group(per_rubric),
        "by_assignment": group_by("assignment", ASSIGNMENTS),
        "by_reference_context": group_by("reference_context", REFERENCE_CONTEXTS),
        "by_rubric_format": group_by("rubric_format", RUBRIC_FORMATS),
        "per_flaw": per_flaw,
        "per_rubric": per_rubric,
    }

    if output_json is not None:
        output_json.parent.mkdir(parents=True, exist_ok=True)
        output_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    if output_md is not None:
        output_md.parent.mkdir(parents=True, exist_ok=True)
        output_md.write_text(render_evaluation_markdown(summary), encoding="utf-8")

    return summary


def render_evaluation_markdown(summary: dict) -> str:
    """Render a deterministic English Markdown report from an evaluation summary."""
    overall = summary["overall"]
    lines = [
        f"# Double-Blind Rubric Evaluation Report ({summary['review_id']})",
        "",
        f"- **Source Branch:** `{summary['source_branch']}`",
        f"- **Blind Run ID:** `{summary['run_id']}`",
        f"- **Reviewer Model:** `{summary['reviewer_metadata']['reviewer_model_name']}`",
        f"- **Rubrics Evaluated:** {overall['n_rubrics']}",
        "",
        "## Overall Summary",
        "",
        "| Metric | Value |",
        "| --- | ---: |",
        f"| Mean Flaw Coverage (0-2) | {overall['mean_flaw_coverage']:.3f} |",
        f"| Explicit Coverage Rate (score=2) | {overall['explicit_coverage_rate']:.1%} |",
        f"| Implementation Bias Rate | {overall['implementation_bias_rate']:.1%} |",
        f"| Mean Format Adherence (0-2) | {overall['mean_format_adherence']:.3f} |",
        f"| Mean Spec Alignment (0-2) | {overall['mean_spec_alignment']:.3f} |",
        f"| Mean Actionability & Clarity (0-2) | {overall['mean_clarity']:.3f} |",
        "",
    ]

    def add_group_table(title: str, group_dict: dict[str, dict]) -> None:
        lines.extend(
            [
                f"## {title}",
                "",
                "| Level | N | Mean Coverage | Explicit Rate | Bias Rate | Format | Spec Align | Clarity |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
            ]
        )
        for level, stats in group_dict.items():
            lines.append(
                f"| `{level}` | {stats['n_rubrics']} | {stats['mean_flaw_coverage']:.3f} | "
                f"{stats['explicit_coverage_rate']:.1%} | {stats['implementation_bias_rate']:.1%} | "
                f"{stats['mean_format_adherence']:.3f} | {stats['mean_spec_alignment']:.3f} | "
                f"{stats['mean_clarity']:.3f} |"
            )
        lines.append("")

    add_group_table("By Assignment", summary["by_assignment"])
    add_group_table("By Reference Context", summary["by_reference_context"])
    add_group_table("By Rubric Format", summary["by_rubric_format"])

    lines.extend(
        [
            "## Per-Flaw Coverage Breakdown",
            "",
            "| Flaw ID | Mean Score | Score 0 | Score 1 | Score 2 |",
            "| --- | ---: | ---: | ---: | ---: |",
        ]
    )
    for flaw_id, stats in summary["per_flaw"].items():
        lines.append(
            f"| `{flaw_id}` | {stats['mean_score']:.3f} | {stats['count_0']} | "
            f"{stats['count_1']} | {stats['count_2']} |"
        )
    lines.append("")

    lines.extend(
        [
            "## Per-Rubric Scores",
            "",
            "| Cell Key | Mean Coverage | Explicit Rate | Bias Flag | Format | Spec Align | Clarity |",
            "| --- | ---: | ---: | --- | ---: | ---: | ---: |",
        ]
    )
    for row in summary["per_rubric"]:
        lines.append(
            f"| `{row['cell_key']}` | {row['mean_flaw_coverage']:.2f} | "
            f"{row['explicit_coverage_rate']:.0%} | {str(row['implementation_bias_flag']).lower()} | "
            f"{row['format_adherence_score']} | {row['spec_alignment_score']} | "
            f"{row['clarity_score']} |"
        )
    lines.append("")
    return "\n".join(lines)


def linear_weighted_kappa(ratings_a: list[int], ratings_b: list[int]) -> float | None:
    """Compute linear-weighted Cohen's kappa on 0-2 ordinal flaw coverage ratings."""
    if len(ratings_a) != len(ratings_b) or not ratings_a:
        raise ValueError("ratings_a and ratings_b must be non-empty lists of equal length")
    for val in (*ratings_a, *ratings_b):
        if val not in (0, 1, 2):
            raise ValueError(f"All ratings must be in {{0, 1, 2}}, got {val}")

    n = len(ratings_a)
    joint = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    marg_a = [0, 0, 0]
    marg_b = [0, 0, 0]
    for a, b in zip(ratings_a, ratings_b):
        joint[a][b] += 1
        marg_a[a] += 1
        marg_b[b] += 1

    d_obs = 0.0
    d_exp = 0.0
    for i in range(3):
        for j in range(3):
            w = abs(i - j) / 2.0
            d_obs += w * (joint[i][j] / n)
            d_exp += w * ((marg_a[i] / n) * (marg_b[j] / n))

    if d_exp == 0.0:
        return None
    return 1.0 - (d_obs / d_exp)


def compute_inter_rater_agreement(scores_path_a: Path, scores_path_b: Path) -> dict:
    """Compute pre-adjudication agreement between two independent evaluation_scores files."""
    data_a = json.loads(scores_path_a.read_text(encoding="utf-8"))
    data_b = json.loads(scores_path_b.read_text(encoding="utf-8"))

    map_a = {
        (item["cell_key"], fs["flaw_id"]): fs["score"]
        for item in data_a["evaluations"]
        for fs in item["flaw_scores"]
    }
    map_b = {
        (item["cell_key"], fs["flaw_id"]): fs["score"]
        for item in data_b["evaluations"]
        for fs in item["flaw_scores"]
    }
    if set(map_a) != set(map_b):
        raise ValueError("Evaluation files do not cover the same (cell_key, flaw_id) pairs")

    keys = sorted(map_a)
    vec_a = [map_a[k] for k in keys]
    vec_b = [map_b[k] for k in keys]
    exact = sum(1 for a, b in zip(vec_a, vec_b) if a == b)
    kappa = linear_weighted_kappa(vec_a, vec_b)

    bias_a = {item["cell_key"]: item["implementation_bias_flag"] for item in data_a["evaluations"]}
    bias_b = {item["cell_key"]: item["implementation_bias_flag"] for item in data_b["evaluations"]}
    bias_exact = sum(1 for k in bias_a if bias_a[k] == bias_b[k])

    return {
        "n_flaw_pairs": len(keys),
        "flaw_exact_agreement": round(exact / len(keys), 4),
        "flaw_linear_weighted_kappa": None if kappa is None else round(kappa, 4),
        "n_bias_pairs": len(bias_a),
        "bias_exact_agreement": round(bias_exact / len(bias_a), 4),
    }


def _read_model_config_for_review(
    source_branch: str, run_id: str, repo_root: Path
) -> dict:
    local_cfg = repo_root / "submissions" / run_id / "MODEL_CONFIG.json"
    if local_cfg.is_file():
        return json.loads(local_cfg.read_text(encoding="utf-8"))
    raw = _run_git(
        ["show", f"{source_branch}:submissions/{run_id}/MODEL_CONFIG.json"],
        cwd=repo_root,
    )
    return json.loads(raw)


def unblind_reviews(
    *,
    score_files: list[Path],
    eval_dir: Path = Path("data/evaluation"),
    repo_root: Path = Path("."),
    output_md: Path | None = None,
    output_json: Path | None = None,
) -> dict:
    """Post-review researcher command: join blind scores with restricted MODEL_CONFIG.json."""
    records: list[dict] = []
    for path in score_files:
        summary = summarize_review(path, eval_dir=eval_dir)
        model_cfg = _read_model_config_for_review(
            summary["source_branch"], summary["run_id"], repo_root
        )
        records.append(
            {
                "review_id": summary["review_id"],
                "source_branch": summary["source_branch"],
                "run_id": summary["run_id"],
                "model_name": model_cfg.get("model_name"),
                "model_family": model_cfg.get("model_family"),
                "model_version_or_id": model_cfg.get("model_version_or_id"),
                "provider": model_cfg.get("provider"),
                "reviewer_model_name": summary["reviewer_metadata"]["reviewer_model_name"],
                "overall": summary["overall"],
                "by_reference_context": summary["by_reference_context"],
                "by_rubric_format": summary["by_rubric_format"],
            }
        )

    result = {
        "schema_version": SCHEMA_VERSION,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "models_compared": len(records),
        "comparisons": records,
    }
    if output_json is not None:
        output_json.parent.mkdir(parents=True, exist_ok=True)
        output_json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if output_md is not None:
        lines = [
            "# Unblinded Cross-Model Evaluation Comparison",
            "",
            "| Model Name | Family | Version / ID | Run ID | Mean Coverage | Explicit Rate | Bias Rate | Format | Spec Align | Clarity |",
            "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
        for rec in records:
            ov = rec["overall"]
            lines.append(
                f"| `{rec['model_name']}` | `{rec['model_family']}` | `{rec['model_version_or_id']}` | "
                f"`{rec['run_id']}` | {ov['mean_flaw_coverage']:.3f} | {ov['explicit_coverage_rate']:.1%} | "
                f"{ov['implementation_bias_rate']:.1%} | {ov['mean_format_adherence']:.3f} | "
                f"{ov['mean_spec_alignment']:.3f} | {ov['mean_clarity']:.3f} |"
            )
        lines.append("")
        output_md.parent.mkdir(parents=True, exist_ok=True)
        output_md.write_text("\n".join(lines), encoding="utf-8")
    return result


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Track 2: Double-blind multi-dimensional rubric evaluation tools"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    stage_cmd = sub.add_parser(
        "stage-blind",
        help="Stage blind rubrics from a generation branch without reading MODEL_CONFIG.json",
    )
    stage_cmd.add_argument("--branch", required=True, type=str)
    stage_cmd.add_argument("--eval-dir", type=Path, default=Path("data/evaluation"))
    stage_cmd.add_argument("--output-root", type=Path, default=Path("reviews"))
    stage_cmd.add_argument("--review-id", type=str, default=None)
    stage_cmd.add_argument("--repo-root", type=Path, default=Path("."))

    val_cmd = sub.add_parser("validate-review", help="Validate evaluation_scores.json")
    val_cmd.add_argument("--scores", required=True, type=Path)
    val_cmd.add_argument("--eval-dir", type=Path, default=Path("data/evaluation"))

    sum_cmd = sub.add_parser("summarize", help="Summarize validated evaluation_scores.json")
    sum_cmd.add_argument("--scores", required=True, type=Path)
    sum_cmd.add_argument("--eval-dir", type=Path, default=Path("data/evaluation"))
    sum_cmd.add_argument("--output", type=Path, default=None)
    sum_cmd.add_argument("--output-json", type=Path, default=None)

    agree_cmd = sub.add_parser("agreement", help="Compute inter-rater weighted Cohen's kappa")
    agree_cmd.add_argument("--scores-a", required=True, type=Path)
    agree_cmd.add_argument("--scores-b", required=True, type=Path)

    unblind_cmd = sub.add_parser(
        "unblind",
        help="Post-review only: join blind reviews with restricted MODEL_CONFIG.json",
    )
    unblind_cmd.add_argument("--scores", required=True, nargs="+", type=Path)
    unblind_cmd.add_argument("--eval-dir", type=Path, default=Path("data/evaluation"))
    unblind_cmd.add_argument("--repo-root", type=Path, default=Path("."))
    unblind_cmd.add_argument("--output", type=Path, default=None)
    unblind_cmd.add_argument("--output-json", type=Path, default=None)

    args = parser.parse_args(argv)

    if args.command == "stage-blind":
        review_dir = stage_blind_packet(
            branch_name=args.branch,
            eval_dir=args.eval_dir,
            output_root=args.output_root,
            review_id=args.review_id,
            repo_root=args.repo_root,
        )
        print(
            json.dumps(
                {
                    "review_id": review_dir.name,
                    "review_dir": str(review_dir),
                    "recommended_branch": f"review/{review_dir.name}",
                    "rubrics_dir": str(review_dir / "blind_packet" / "rubrics"),
                    "scores_template": str(review_dir / "evaluation_scores_template.json"),
                },
                indent=2,
            )
        )
    elif args.command == "validate-review":
        report = validate_review(args.scores, eval_dir=args.eval_dir)
        print(json.dumps(report, indent=2))
        if not report["valid"]:
            raise SystemExit(1)
    elif args.command == "summarize":
        out_json = args.output_json or (args.scores.parent / "evaluation_summary.json")
        out_md = args.output or (args.scores.parent / "evaluation_report.md")
        summary = summarize_review(
            args.scores, eval_dir=args.eval_dir, output_md=out_md, output_json=out_json
        )
        print(
            json.dumps(
                {
                    "review_id": summary["review_id"],
                    "overall": summary["overall"],
                    "summary_json": str(out_json),
                    "report_md": str(out_md),
                },
                indent=2,
            )
        )
    elif args.command == "agreement":
        print(json.dumps(compute_inter_rater_agreement(args.scores_a, args.scores_b), indent=2))
    elif args.command == "unblind":
        result = unblind_reviews(
            score_files=args.scores,
            eval_dir=args.eval_dir,
            repo_root=args.repo_root,
            output_md=args.output,
            output_json=args.output_json,
        )
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
