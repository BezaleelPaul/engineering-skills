"""Tests for secrets_scan.py: token formats, placeholders and env references."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "secrets_scan.py"
spec = importlib.util.spec_from_file_location("secrets_scan", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SecretTests(unittest.TestCase):
    def test_private_key_block_flagged(self):
        text = "-----BEGIN RSA PRIVATE KEY-----\nMIIE...\n"
        findings = mod.scan_text(text)
        self.assertTrue(any(f["rule"] == "private-key" for f in findings))

    def test_aws_key_flagged(self):
        findings = mod.scan_text("aws_key = 'AKIAIOSFODNN7EXAMPLE'\n")
        self.assertTrue(any(f["rule"] == "aws-access-key" for f in findings))

    def test_github_token_flagged(self):
        findings = mod.scan_text("token = 'ghp_1234567890abcdefghijABCDEFGHIJ'\n")
        self.assertTrue(any(f["rule"] == "github-token" for f in findings))

    def test_generic_secret_flagged(self):
        findings = mod.scan_text('api_key = "s3cr3t-value-1234"\n')
        self.assertTrue(any(f["rule"] == "generic-secret" for f in findings))

    def test_placeholder_ignored(self):
        findings = mod.scan_text('password = "changeme"\n')
        self.assertFalse(any(f["rule"] == "generic-secret" for f in findings))

    def test_env_reference_ignored(self):
        findings = mod.scan_text('token = os.environ["TOKEN"]\n')
        self.assertFalse(any(f["rule"] == "generic-secret" for f in findings))

    def test_shell_variable_ignored(self):
        findings = mod.scan_text('API_KEY="${API_KEY}"\n')
        self.assertFalse(any(f["rule"] == "generic-secret" for f in findings))

    def test_short_value_ignored(self):
        findings = mod.scan_text('token = "abc"\n')
        self.assertFalse(any(f["rule"] == "generic-secret" for f in findings))

    def test_scan_skips_binary_and_vcs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.py").write_text("print('ok')\n")
            (root / "image.png").write_bytes(b"\x89PNG")
            (root / ".git").mkdir()
            (root / ".git" / "config").write_text("token = 'ghp_1234567890abcdefghij'")
            result = mod.scan(root, [])
            self.assertEqual(result["files"], 1)
            self.assertEqual(result["findings"], [])

    def test_exclude_pattern(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "fixtures").mkdir()
            (root / "fixtures" / "creds.txt").write_text("AKIAIOSFODNN7EXAMPLE")
            self.assertEqual(mod.scan(root, [])["findings"] != [], True)
            self.assertEqual(mod.scan(root, ["fixtures"])["findings"], [])


if __name__ == "__main__":
    unittest.main()
