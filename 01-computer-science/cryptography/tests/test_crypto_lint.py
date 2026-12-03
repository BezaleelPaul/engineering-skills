"""Tests for crypto_lint.py: weak primitives and misuse detection."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "crypto_lint.py"
spec = importlib.util.spec_from_file_location("crypto_lint", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CryptoTests(unittest.TestCase):
    def test_md5_warns(self):
        findings = mod.scan_text("import hashlib\nh = hashlib.md5(b'x')\n")
        self.assertTrue(any(f["rule"] == "weak-hash" for f in findings))

    def test_ecb_is_error(self):
        findings = mod.scan_text("from Crypto.Cipher import AES\nAES.new(k, AES.MODE_ECB)\n")
        self.assertTrue(any(f["rule"] == "ecb-mode" and f["level"] == "error" for f in findings))

    def test_random_near_secret_is_error(self):
        findings = mod.scan_text("import random\ntoken = random.choice(alphabet)\n")
        self.assertTrue(any(f["rule"] == "insecure-random" for f in findings))

    def test_random_without_secret_context_ignored(self):
        findings = mod.scan_text("import random\nroll = random.randint(1, 6)\n")
        self.assertFalse(any(f["rule"] == "insecure-random" for f in findings))

    def test_verify_false_is_error(self):
        findings = mod.scan_text("requests.get(url, verify=False)\n")
        self.assertTrue(any(f["rule"] == "tls-verify-off" for f in findings))

    def test_weak_pbkdf2_iterations(self):
        findings = mod.scan_text("hashlib.pbkdf2_hmac('sha256', b'p', b's', 1000)\n")
        self.assertTrue(any(f["rule"] == "weak-pbkdf2" for f in findings))

    def test_strong_pbkdf2_passes(self):
        findings = mod.scan_text("hashlib.pbkdf2_hmac('sha256', b'p', b's', 210000)\n")
        self.assertFalse(any(f["rule"] == "weak-pbkdf2" for f in findings))

    def test_hardcoded_secret(self):
        findings = mod.scan_text("api_key = 'abcdef1234567890'\n")
        self.assertTrue(any(f["rule"] == "hardcoded-secret" for f in findings))

    def test_placeholder_secret_ignored(self):
        findings = mod.scan_text("password = 'changeme'\n")
        self.assertFalse(any(f["rule"] == "hardcoded-secret" for f in findings))

    def test_env_secret_ignored(self):
        findings = mod.scan_text("token = os.environ['TOKEN']\n")
        self.assertFalse(any(f["rule"] == "hardcoded-secret" for f in findings))

    def test_comments_skipped(self):
        findings = mod.scan_text("# hashlib.md5(b'x')\n")
        self.assertEqual(findings, [])

    def test_scan_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a.py").write_text("import hashlib\nhashlib.sha1(b'x')\n")
            result = mod.scan(Path(tmp))
            self.assertEqual(result["files"], 1)
            self.assertEqual(result["errors"], 0)
            self.assertEqual(result["warnings"], 1)


if __name__ == "__main__":
    unittest.main()
