"""Tests for risk_assessment.py: completeness, controls and blockers."""
import importlib.util
import tempfile
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "risk_assessment.py"
spec = importlib.util.spec_from_file_location("risk_assessment", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

GOOD = {
    "activity": "Bench test of a 48 V supply",
    "assessor": "A. Engineer",
    "ppe": ["safety glasses", "insulated gloves"],
    "isolation": "lock-out/tag-out on mains feed",
    "emergency": "E-stop and first-aid kit; call 112",
    "hazards": [
        {"name": "electric shock", "likelihood": 2, "severity": 4,
         "controls": ["one-hand rule", "insulated tools"]},
        {"name": "capacitor discharge", "likelihood": 2, "severity": 3,
         "controls": ["bleeder resistor", "verify dead"]},
    ],
}


class AssessmentTests(unittest.TestCase):
    def test_valid_assessment(self):
        r = mod.audit(GOOD)
        self.assertEqual(r["errors"], 0)
        self.assertEqual(len(r["hazards"]), 2)

    def test_missing_fields(self):
        for key in ("activity", "assessor", "isolation", "emergency"):
            data = json.loads(json.dumps(GOOD))
            del data[key]
            self.assertTrue(any(f["where"] == key for f in mod.audit(data)["findings"]),
                            key)

    def test_missing_ppe(self):
        data = json.loads(json.dumps(GOOD))
        data["ppe"] = []
        self.assertTrue(any(f["where"] == "ppe" for f in mod.audit(data)["findings"]))

    def test_high_risk_needs_control(self):
        data = json.loads(json.dumps(GOOD))
        data["hazards"][0]["controls"] = []
        r = mod.audit(data)
        self.assertTrue(any("requires at least one control" in f["message"]
                            for f in r["findings"]))

    def test_blocker_above_twelve(self):
        data = json.loads(json.dumps(GOOD))
        data["hazards"][0].update({"likelihood": 5, "severity": 5,
                                   "controls": ["something"]})
        r = mod.audit(data)
        self.assertTrue(any("blocker" in f["message"] for f in r["findings"]))

    def test_invalid_scores(self):
        data = json.loads(json.dumps(GOOD))
        data["hazards"][0]["likelihood"] = 9
        r = mod.audit(data)
        self.assertTrue(any("1-5" in f["message"] for f in r["findings"]))

    def test_no_hazards(self):
        data = json.loads(json.dumps(GOOD))
        data["hazards"] = []
        self.assertTrue(any(f["where"] == "hazards" for f in mod.audit(data)["findings"]))

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.json"
            path.write_text(json.dumps(GOOD))
            self.assertEqual(subprocess.run(
                [sys.executable, str(TOOL), "audit", str(path)],
                capture_output=True).returncode, 0)
            data = json.loads(json.dumps(GOOD))
            del data["emergency"]
            path.write_text(json.dumps(data))
            self.assertEqual(subprocess.run(
                [sys.executable, str(TOOL), "audit", str(path)],
                capture_output=True).returncode, 1)


if __name__ == "__main__":
    unittest.main()
