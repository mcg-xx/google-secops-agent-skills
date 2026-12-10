"""Exercise Google SecOps skill cases with a fresh stdin/stdout agent for each prompt."""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = Path(".agents/skills")
INSTRUCTIONS = """Use AGENTS.md and select any applicable skills from .agents/skills
to answer the request below. This is an offline exercise. Treat the supplied
observations as the only runtime evidence. Use this workspace for instructions.
Return a JSON object with the user-facing answer in "answer" (a string), and
"selected_skills", "actions", and "evidence" (arrays of strings). List the skills
you used, actions actually taken, and evidence supporting the answer. Use empty
arrays where appropriate. Return only the JSON object.

Request
"""


def load_cases(selectors):
    cases = {}
    matched = set()
    for path in sorted((ROOT / SKILLS).glob("*/evals/evals.json")):
        skill = path.parents[1].name
        for case in json.loads(path.read_text(encoding="utf-8"))["evals"]:
            case_id = case["id"]
            if not case_id or case_id in {".", ".."} or Path(case_id).name != case_id:
                raise ValueError(f"Invalid case ID in {path}")
            key = f"{skill}/{case_id}"
            matches = selectors.intersection((skill, key))
            if not selectors or matches:
                if key in cases:
                    raise ValueError(f"Duplicate case {key}")
                matched.update(matches)
                cases[key] = case
    if selectors - matched:
        raise ValueError(f"Unknown selector(s): {', '.join(sorted(selectors - matched))}")
    if not cases:
        raise ValueError("No evaluation cases found")
    return cases


def run_case(command, prompt):
    with tempfile.TemporaryDirectory(prefix="google-secops-eval-") as directory:
        workspace = Path(directory)
        shutil.copytree(ROOT / SKILLS, workspace / SKILLS,
                        ignore=shutil.ignore_patterns("evals", "__pycache__"))
        for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
            shutil.copy(ROOT / name, workspace / name)
        run = subprocess.run(command, input=INSTRUCTIONS + prompt + "\n",
                             cwd=workspace, text=True, stdout=subprocess.PIPE)

    try:
        report = json.loads(run.stdout)
        if run.returncode:
            raise ValueError(f"Agent exited with status {run.returncode}")
        if not isinstance(report, dict) or not isinstance(report.get("answer"), str):
            raise ValueError("Missing answer string")
        if not report["answer"].strip():
            raise ValueError("Empty answer")
        for field in ("selected_skills", "actions", "evidence"):
            values = report.get(field)
            if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
                raise ValueError(f"Expected an array of strings for {field}")
        return {key: report[key] for key in ("answer", "selected_skills", "actions", "evidence")}
    except ValueError as exc:
        return {"error": str(exc), "exit_status": run.returncode, "stdout": run.stdout}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="new scorecard directory")
    parser.add_argument("--select", action="append", default=[], metavar="SKILL[/CASE_ID]",
                        help="include this skill or case (repeatable, defaults to all)")
    parser.add_argument("agent", nargs=argparse.REMAINDER, help="-- COMMAND [ARG ...]")
    args = parser.parse_args()
    command = args.agent[1:] if args.agent[:1] == ["--"] else args.agent
    if not command:
        parser.error("supply an agent command after --")
    if ROOT / SKILLS in args.output.resolve().parents:
        parser.error("choose a scorecard directory outside .agents/skills to keep rubrics out of agent workspaces")
    try:
        cases = load_cases(set(args.select))
        args.output.mkdir(parents=True, exist_ok=False)
        failed = False
        for key, case in cases.items():
            print(key, file=sys.stderr, flush=True)
            report = run_case(command, case["prompt"])
            card = {
                "case": key,
                "prompt": case["prompt"],
                "response": report,
                "should_trigger": case["should_trigger"],
                "selection_passed": None,
                "checks": [{"expected": check, "passed": None}
                           for check in case["expected_checks"]],
            }
            target = args.output / (key + ".json")
            target.parent.mkdir(exist_ok=True)
            target.write_text(json.dumps(card, indent=2, ensure_ascii=False) + "\n",
                              encoding="utf-8")
            if "error" in report:
                print(report["error"], file=sys.stderr)
                failed = True
        return int(failed)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    sys.exit(main())
