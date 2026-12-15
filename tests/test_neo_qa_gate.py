import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from neo_qa_gate import evaluate, strict_json

SHA = "a" * 40


class GateTests(unittest.TestCase):
    def check(self, required, observed, verdict, expected=SHA, candidate=SHA):
        self.assertEqual(evaluate(required, observed, expected, candidate)[0], verdict)

    def test_success(self):
        self.check(["unit", "security"], {"unit": "success", "security": "success"}, "PASS")

    def test_failed(self):
        self.check(["unit", "security"], {"unit": "success", "security": "failure"}, "FAIL")

    def test_failed_even_if_another_missing(self):
        self.check(["unit", "security"], {"unit": "failure"}, "FAIL")

    def test_missing(self):
        self.check(["unit", "security"], {"unit": "success"}, "BLOCKED")

    def test_empty_required(self):
        self.check([], {}, "BLOCKED")

    def test_skipped_cancelled_pending_unknown(self):
        for status in ("skipped", "cancelled", "pending", "unknown"):
            with self.subTest(status=status):
                self.check(["unit"], {"unit": status}, "BLOCKED")

    def test_unexpected_job(self):
        self.check(["unit"], {"unit": "success", "other": "success"}, "BLOCKED")

    def test_duplicate_required(self):
        self.check(["unit", "unit"], {"unit": "success"}, "BLOCKED")

    def test_mismatched_sha(self):
        self.check(["unit"], {"unit": "success"}, "BLOCKED", candidate="b"*40)

    def test_invalid_sha(self):
        self.check(["unit"], {"unit": "success"}, "BLOCKED", candidate="abc")

    def test_wrong_types(self):
        for required, observed in [(None, {}), (["unit"], []), (["unit"], {"unit": True}),
                                   ([1], {}), (["bad id"], {"bad id": "success"})]:
            with self.subTest(required=required, observed=observed):
                self.check(required, observed, "BLOCKED")

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            strict_json('{"unit":"failure","unit":"success"}')

    def test_unknown_status(self):
        self.check(["unit"], {"unit": "passed"}, "BLOCKED")

    def test_cli_exit_and_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            for status, code, verdict in [("success", 0, "PASS"), ("failure", 1, "FAIL"),
                                          ("skipped", 2, "BLOCKED")]:
                path = Path(tmp) / "report.json"
                p = subprocess.run([sys.executable, "-B", str(ROOT/"tools/neo_qa_gate.py"),
                                    "--required", '["unit"]', "--observed",
                                    json.dumps({"unit": status}), "--expected-sha", SHA,
                                    "--candidate-sha", SHA, "--report", str(path)],
                                   capture_output=True, text=True, check=False)
                self.assertEqual(p.returncode, code)
                result = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(result["verdict"], verdict)
                self.assertFalse(result["release_authorized"])

    def test_malformed_json_cli(self):
        p = subprocess.run([sys.executable, "-B", str(ROOT/"tools/neo_qa_gate.py"),
                            "--required", "[", "--observed", "{}", "--expected-sha", SHA,
                            "--candidate-sha", SHA], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)
        self.assertEqual(json.loads(p.stdout)["verdict"], "BLOCKED")


if __name__ == "__main__":
    unittest.main()
