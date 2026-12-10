import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CASE = "using-google-secops-api/case-1"
AGENT = """
import json, sys
from pathlib import Path

assert Path('.agents/skills/google-secops/SKILL.md').is_file()
assert not list(Path('.agents/skills').rglob('evals.json'))
prompt = sys.stdin.read()
print(json.dumps(dict(answer=prompt, selected_skills=['using-google-secops-api'],
                      actions=[], evidence=[])))
"""


class EvalRunnerTest(unittest.TestCase):
    def test_blind_prompt_and_gradeable_scorecard(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "scores"
            command = [sys.executable, str(ROOT / "scripts/run_evals.py"),
                       "--output", str(output), "--select", CASE, "--",
                       sys.executable, "-c", AGENT]
            subprocess.run(command, check=True, capture_output=True)
            (path,) = output.rglob("*.json")
            card = json.loads(path.read_text())
            prompt = card["response"]["answer"]
            self.assertEqual(card["case"], CASE)
            self.assertIn(card["prompt"], prompt)
            self.assertIsNone(card["selection_passed"])
            for check in card["checks"]:
                self.assertNotIn(check["expected"], prompt)
                self.assertIsNone(check["passed"])
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
