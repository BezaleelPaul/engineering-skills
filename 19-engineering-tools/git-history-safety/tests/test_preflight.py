"""Tests for preflight.sh: clean repo passes, dirty repo warns, detached blocks."""
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "preflight.sh"


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def run(repo: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", str(TOOL)], cwd=repo, capture_output=True, text=True)


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "work"
        self.repo.mkdir()
        remote = Path(self.tmp.name) / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "config", "user.email", "test@example.com")
        git(self.repo, "config", "user.name", "Test")
        (self.repo / "a.txt").write_text("a")
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-q", "-m", "initial")
        git(self.repo, "remote", "add", "origin", str(remote))
        git(self.repo, "push", "-q", "-u", "origin", "main")

    def tearDown(self):
        self.tmp.cleanup()

    def test_clean_repo_is_safe(self):
        result = run(self.repo)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("status:   safe", result.stdout)

    def test_dirty_repo_warns(self):
        (self.repo / "a.txt").write_text("changed")
        result = run(self.repo)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("uncommitted", result.stdout)

    def test_detached_head_blocks(self):
        git(self.repo, "checkout", "-q", "--detach")
        result = run(self.repo)
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("detached", result.stdout)

    def test_json_is_parseable(self):
        import json
        result = subprocess.run(["bash", str(TOOL), "--json"], cwd=self.repo,
                                capture_output=True, text=True)
        data = json.loads(result.stdout)
        self.assertEqual(data["status"], "safe")
        self.assertEqual(data["branch"], "main")

    def test_outside_repo_blocks(self):
        with tempfile.TemporaryDirectory() as other:
            result = run(Path(other))
            self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
