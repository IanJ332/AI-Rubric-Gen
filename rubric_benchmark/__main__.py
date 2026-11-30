"""Offline command-line interface."""

import argparse
import json
from dataclasses import asdict
from pathlib import Path
import sys

from .matrix import load_matrix
from .track_evaluate import main as evaluate_main
from .track_generate import main as generate_main


def main() -> None:
    if len(sys.argv) >= 2 and sys.argv[1] == "generate-track":
        generate_main(sys.argv[2:])
        return
    if len(sys.argv) >= 2 and sys.argv[1] == "evaluate-track":
        evaluate_main(sys.argv[2:])
        return

    parser = argparse.ArgumentParser(
        description="CS50x 2026 Rubric Benchmark CLI (matrix | generate-track | evaluate-track)"
    )
    subcommands = parser.add_subparsers(dest="command", required=True)
    matrix_command = subcommands.add_parser("matrix", help="Print the condition matrix as JSON")
    matrix_command.add_argument("--config", required=True, type=Path, help="Experiment TOML file")
    subcommands.add_parser("generate-track", help="Track 1: isolated rubric generation tools")
    subcommands.add_parser("evaluate-track", help="Track 2: double-blind evaluation tools")
    args = parser.parse_args()

    try:
        conditions = load_matrix(args.config)
    except (OSError, ValueError) as error:
        matrix_command.error(str(error))

    records = [
        {"condition_id": condition.condition_id, **asdict(condition)}
        for condition in conditions
    ]
    print(json.dumps(records, indent=2))


if __name__ == "__main__":
    main()
