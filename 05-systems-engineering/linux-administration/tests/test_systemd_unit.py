"""Tests for systemd_unit.py: required keys, restart and hardening checks."""
import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "systemd_unit.py"
spec = importlib.util.spec_from_file_location("systemd_unit", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

GOOD = """
[Unit]
Description=Example service

[Service]
Type=simple
User=app
ExecStart=/usr/local/bin/app --serve
Restart=on-failure
RestartSec=2
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes

[Install]
WantedBy=multi-user.target
"""


def write(tmp: Path, body: str) -> Path:
    path = tmp / "example.service"
    path.write_text(textwrap.dedent(body), encoding="utf-8")
    return path


class UnitTests(unittest.TestCase):
    def test_good_unit_has_no_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = mod.audit(write(Path(tmp), GOOD))
            self.assertEqual(result["errors"], 0)
            self.assertIn("NoNewPrivileges", result["hardening_present"])

    def test_missing_execstart_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "[Service]\nType=simple\n")
            result = mod.audit(path)
            self.assertEqual(result["errors"], 1)
            self.assertTrue(any("ExecStart" in f["key"] for f in result["findings"]))

    def test_missing_service_section_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = mod.audit(write(Path(tmp), "[Unit]\nDescription=x\n"))
            self.assertGreaterEqual(result["errors"], 1)

    def test_restart_without_restartsec_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "[Service]\nUser=app\nExecStart=/bin/app\nRestart=always\n")
            result = mod.audit(path)
            self.assertTrue(any(f["key"] == "RestartSec" for f in result["findings"]))

    def test_root_user_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "[Service]\nUser=root\nExecStart=/bin/app\n")
            result = mod.audit(path)
            self.assertTrue(any(f["key"] == "User" and f["level"] == "warning"
                                for f in result["findings"]))

    def test_hardening_score_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = mod.audit(write(Path(tmp), GOOD))
            present, total = result["hardening_score"].split("/")
            self.assertEqual(int(total), 10)
            self.assertGreaterEqual(int(present), 3)

    def test_unparseable_file_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.service"
            path.write_text("not an ini file")
            with self.assertRaises(mod.UnitError):
                mod.audit(path)

    def test_json_output_shape(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = mod.audit(write(Path(tmp), GOOD))
            for key in ("file", "type", "hardening_score", "findings"):
                self.assertIn(key, result)


if __name__ == "__main__":
    unittest.main()


class StrictModeTests(unittest.TestCase):
    def test_warnings_pass_without_strict(self):
        import subprocess, sys
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "[Service]\nUser=root\nExecStart=/bin/app\n")
            base = [sys.executable, str(TOOL), "audit", str(path)]
            self.assertEqual(subprocess.run(base, capture_output=True).returncode, 0)
            self.assertEqual(
                subprocess.run(base + ["--strict"], capture_output=True).returncode, 1)
