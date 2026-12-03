"""Tests for log_triage.py: grouping, level filter and clean logs."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "log_triage.py"
spec = importlib.util.spec_from_file_location("log_triage", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

LOG = """
INFO starting service
ERROR request failed for order 1234 path=/api/orders/1234
INFO retrying
ERROR request failed for order 5678 path=/api/orders/5678
FATAL database connection refused at 10.0.0.5:5432
ERROR request failed for order 9012 path=/api/orders/9012
INFO done
"""


class TriageTests(unittest.TestCase):
    def test_groups_variants_by_fingerprint(self):
        result = mod.scan(LOG)
        self.assertEqual(result["error_lines"], 4)
        self.assertEqual(result["signatures"], 2)

    def test_most_frequent_first(self):
        result = mod.scan(LOG)
        self.assertEqual(result["ranked"][0]["count"], 3)
        self.assertIn("request failed", result["ranked"][0]["signature"])

    def test_tracks_line_range(self):
        result = mod.scan(LOG)
        top = result["ranked"][0]
        self.assertLess(top["first_line"], top["last_line"])

    def test_level_filter(self):
        result = mod.scan(LOG, "fatal")
        self.assertEqual(result["error_lines"], 1)
        self.assertIn("database", result["ranked"][0]["signature"])

    def test_clean_log(self):
        result = mod.scan("INFO a\nINFO b\n")
        self.assertEqual(result["error_lines"], 0)
        self.assertEqual(result["ranked"], [])

    def test_numbers_normalised(self):
        a = mod.fingerprint("ERROR timeout after 30ms id=1")
        b = mod.fingerprint("ERROR timeout after 90ms id=2")
        self.assertEqual(a, b)

    def test_paths_normalised(self):
        a = mod.fingerprint("ERROR open /var/log/app/one.log")
        b = mod.fingerprint("ERROR open /var/log/app/two.log")
        self.assertEqual(a, b)

    def test_non_error_words_not_counted(self):
        result = mod.scan("INFO error budget is fine\n")
        self.assertEqual(result["error_lines"], 0)

    def test_traceback_lines_counted(self):
        result = mod.scan("Traceback (most recent call last):\nValueError: bad\n")
        self.assertGreaterEqual(result["error_lines"], 1)

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "nope.log"
            import subprocess, sys
            code = subprocess.run([sys.executable, str(TOOL), "scan", str(missing)],
                                  capture_output=True).returncode
            self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()


    def test_ip_normalised(self):
        a = mod.fingerprint("FATAL connection refused at 10.0.0.5:5432")
        b = mod.fingerprint("FATAL connection refused at 192.168.1.9:5432")
        self.assertEqual(a, b)
        self.assertIn("<ip>", a)
