"""Tests for pipeline_lint.py: tests, secrets, pinning and deploy protection."""
import importlib.util
import tempfile
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "pipeline_lint.py"
spec = importlib.util.spec_from_file_location("pipeline_lint", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

GOOD = """
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608
      - run: pytest -q
      - run: echo done
"""


class PipelineTests(unittest.TestCase):
    def test_good_workflow_has_no_errors(self):
        result = mod.lint(__import__("yaml").safe_load(GOOD))
        self.assertEqual(result["errors"], 0)

    def test_missing_test_step_is_error(self):
        doc = __import__("yaml").safe_load(GOOD)
        doc["jobs"]["test"]["steps"] = [{"run": "echo hi"}]
        result = mod.lint(doc)
        self.assertTrue(any("run tests" in f["message"] for f in result["findings"]))

    def test_unpinned_action_warns(self):
        doc = __import__("yaml").safe_load(GOOD)
        doc["jobs"]["test"]["steps"][0] = {"uses": "actions/checkout@v4"}
        result = mod.lint(doc)
        self.assertTrue(any("not pinned" in f["message"] for f in result["findings"]))

    def test_plaintext_secret_is_error(self):
        doc = __import__("yaml").safe_load(GOOD)
        doc["jobs"]["test"]["steps"][1]["env"] = {"API_TOKEN": "abcdef123456"}
        result = mod.lint(doc)
        self.assertTrue(any("plaintext secret" in f["message"] for f in result["findings"]))
        self.assertEqual(result["errors"], 1)

    def test_secret_expression_is_allowed(self):
        doc = __import__("yaml").safe_load(GOOD)
        doc["jobs"]["test"]["steps"][1]["env"] = {"API_TOKEN": "${{ secrets.TOKEN }}"}
        self.assertEqual(mod.lint(doc)["errors"], 0)

    def test_missing_timeout_warns(self):
        doc = __import__("yaml").safe_load(GOOD)
        del doc["jobs"]["test"]["timeout-minutes"]
        result = mod.lint(doc)
        self.assertTrue(any("timeout" in f["message"] for f in result["findings"]))

    def test_deploy_without_environment_warns(self):
        doc = __import__("yaml").safe_load(GOOD)
        doc["jobs"]["deploy"] = {
            "runs-on": "ubuntu-latest",
            "timeout-minutes": 5,
            "steps": [{"run": "kubectl apply -f k8s/"}],
        }
        result = mod.lint(doc)
        self.assertTrue(any("protected environment" in f["message"] for f in result["findings"]))

    def test_missing_jobs_is_error(self):
        result = mod.lint({"on": ["push"]})
        self.assertTrue(any("no jobs" in f["message"] for f in result["findings"]))

    def test_yaml_boolean_on_key(self):
        # PyYAML parses `on:` as True; the linter must still see triggers.
        doc = {"on": ["push"], "jobs": {"t": {"runs-on": "ubuntu",
               "timeout-minutes": 5, "steps": [{"run": "pytest"}]}}}
        self.assertEqual(mod.lint(doc)["errors"], 0)

    def test_strict_mode_fails_on_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "wf.yml"
            path.write_text("on: [push]\njobs:\n  t:\n    runs-on: ubuntu-latest\n"
                            "    steps:\n      - run: pytest\n")
            base = [sys.executable, str(TOOL), str(path)]
            self.assertEqual(subprocess.run(base, capture_output=True).returncode, 0)
            self.assertEqual(subprocess.run(base + ["--strict"], capture_output=True).returncode, 1)


if __name__ == "__main__":
    unittest.main()
