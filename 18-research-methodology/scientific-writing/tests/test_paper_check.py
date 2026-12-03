"""Tests for paper_check.py: structure, abstract, evidence and claims."""
import importlib.util
import tempfile
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "paper_check.py"
spec = importlib.util.spec_from_file_location("paper_check", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

WORDS = " ".join(["analysis"] * 120)
GOOD = f"""
# Abstract
{WORDS}

# Introduction
Caches matter; prior work (Figure 1) establishes the baseline.

# Methods
We run three benchmarks with five seeds and report variance.

# Results
The design improves throughput by 12% (Figure 2, Table 1).

# Discussion
The gain comes from fewer misses; costs are discussed below.

# Limitations
Only three benchmarks and one process node.

# Conclusion
A modest, measured improvement with clear limits.

# References
[1] Prior work.
"""


class PaperTests(unittest.TestCase):
    def test_valid_manuscript(self):
        r = mod.audit(GOOD)
        self.assertEqual(r["errors"], 0)
        self.assertGreaterEqual(r["figure_refs"], 2)

    def test_missing_section_is_error(self):
        text = GOOD.replace("# Methods", "# Approach")
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "methods" and f["level"] == "error"
                            for f in r["findings"]))

    def test_missing_limitations_warns(self):
        text = GOOD.split("# Limitations")[0] + GOOD.split("# Conclusion")[1]
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "limitations" for f in r["findings"]))

    def test_short_abstract_warns(self):
        text = GOOD.replace(WORDS, "Short abstract.")
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "abstract" for f in r["findings"]))

    def test_no_figures_warns(self):
        text = GOOD.replace("(Figure 1)", "").replace("(Figure 2, Table 1)", "")
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "figures" for f in r["findings"]))

    def test_absolute_claim_warns(self):
        text = GOOD.replace("A modest, measured improvement",
                            "This proves the design is revolutionary")
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "claims" for f in r["findings"]))

    def test_empty_rejected(self):
        with self.assertRaises(mod.PaperError):
            mod.audit("   ")

    def test_cli_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "paper.md"
            path.write_text(GOOD)
            self.assertEqual(subprocess.run(
                [sys.executable, str(TOOL), "audit", str(path)],
                capture_output=True).returncode, 0)
            path.write_text("# Abstract\nShort.\n")
            self.assertEqual(subprocess.run(
                [sys.executable, str(TOOL), "audit", str(path)],
                capture_output=True).returncode, 1)


if __name__ == "__main__":
    unittest.main()
