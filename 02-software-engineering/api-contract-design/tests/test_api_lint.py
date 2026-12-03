"""Tests for api_lint.py: required metadata, responses and strict mode."""
import importlib.util
import tempfile
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "api_lint.py"
spec = importlib.util.spec_from_file_location("api_lint", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

VALID = {
    "openapi": "3.0.3",
    "info": {"title": "Demo", "version": "1.0.0"},
    "servers": [{"url": "https://api.example.com"}],
    "components": {"securitySchemes": {"bearer": {"type": "http", "scheme": "bearer"}}},
    "paths": {
        "/items": {
            "get": {
                "summary": "List items",
                "responses": {"200": {"description": "ok"}, "default": {"description": "err"}},
            },
            "post": {
                "summary": "Create item",
                "requestBody": {"required": True, "content": {}},
                "responses": {"201": {"description": "created"}, "400": {"description": "bad"}},
            },
        }
    },
}


class ApiLintTests(unittest.TestCase):
    def test_valid_spec_has_no_errors(self):
        result = mod.lint(VALID)
        self.assertEqual(result["errors"], 0)

    def test_missing_version_is_error(self):
        spec = json.loads(json.dumps(VALID))
        del spec["info"]["version"]
        result = mod.lint(spec)
        self.assertGreaterEqual(result["errors"], 1)

    def test_missing_responses_is_error(self):
        spec = json.loads(json.dumps(VALID))
        del spec["paths"]["/items"]["get"]["responses"]
        result = mod.lint(spec)
        self.assertTrue(any("no responses" in f["message"] for f in result["findings"]))

    def test_no_error_response_warns(self):
        spec = json.loads(json.dumps(VALID))
        spec["paths"]["/items"]["get"]["responses"] = {"200": {"description": "ok"}}
        result = mod.lint(spec)
        self.assertTrue(any("error response" in f["message"] for f in result["findings"]))

    def test_write_without_body_warns(self):
        spec = json.loads(json.dumps(VALID))
        del spec["paths"]["/items"]["post"]["requestBody"]
        result = mod.lint(spec)
        self.assertTrue(any("requestBody" in f["message"] for f in result["findings"]))

    def test_duplicate_parameter_is_error(self):
        spec = json.loads(json.dumps(VALID))
        spec["paths"]["/items"]["get"]["parameters"] = [
            {"name": "q", "in": "query"},
            {"name": "q", "in": "query"},
        ]
        result = mod.lint(spec)
        self.assertTrue(any("duplicate parameter" in f["message"] for f in result["findings"]))

    def test_missing_paths_is_error(self):
        spec = json.loads(json.dumps(VALID))
        spec["paths"] = {}
        result = mod.lint(spec)
        self.assertTrue(any("no paths" in f["message"] for f in result["findings"]))

    def test_strict_mode_fails_on_warnings(self):
        spec = json.loads(json.dumps(VALID))
        spec["servers"] = []
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "spec.json"
            path.write_text(json.dumps(spec))
            base = [sys.executable, str(TOOL), str(path)]
            self.assertEqual(subprocess.run(base, capture_output=True).returncode, 0)
            self.assertEqual(
                subprocess.run(base + ["--strict"], capture_output=True).returncode, 1)

    def test_malformed_json_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text("{not json")
            self.assertEqual(
                subprocess.run([sys.executable, str(TOOL), str(path)],
                               capture_output=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()
