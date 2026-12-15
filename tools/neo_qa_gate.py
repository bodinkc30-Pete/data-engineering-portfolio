"""Fail-closed CI gate. Evaluates supplied job results; does not attest provenance."""
import argparse
import json
import re
from pathlib import Path

SHA = re.compile(r"[0-9a-f]{40}\Z")
JOB = re.compile(r"[A-Za-z_][A-Za-z0-9_-]{0,99}\Z")
STATES = {"success", "failure", "cancelled", "skipped", "pending", "unknown"}
EXIT = {"PASS": 0, "FAIL": 1, "BLOCKED": 2}


def evaluate(required, observed, expected_sha, candidate_sha):
    """Return a scoped CI verdict, never deployment authorization."""
    if not all(isinstance(s, str) and SHA.fullmatch(s)
               for s in (expected_sha, candidate_sha)) or expected_sha != candidate_sha:
        return "BLOCKED", "invalid or mismatched candidate SHA"
    if (not isinstance(required, list) or not required
            or any(not isinstance(j, str) or not JOB.fullmatch(j) for j in required)
            or len(set(required)) != len(required)):
        return "BLOCKED", "invalid required job IDs"
    if not isinstance(observed, dict) or any(
        not isinstance(k, str) or not JOB.fullmatch(k)
        or not isinstance(v, str) or v not in STATES
        for k, v in observed.items()
    ):
        return "BLOCKED", "invalid observed job results"
    failed = sorted(j for j in required if observed.get(j) == "failure")
    if failed:
        return "FAIL", "failed required jobs: " + ", ".join(failed)
    incomplete = sorted(j for j in required if observed.get(j) != "success")
    if incomplete:
        return "BLOCKED", "missing or non-success jobs: " + ", ".join(incomplete)
    if set(observed) != set(required):
        return "BLOCKED", "unexpected observed job IDs"
    return "PASS", "all declared required jobs succeeded"


def strict_json(value):
    def pairs(items):
        result = {}
        for key, val in items:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = val
        return result
    return json.loads(value, object_pairs_hook=pairs)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--required", required=True)
    parser.add_argument("--observed", required=True)
    parser.add_argument("--expected-sha", required=True)
    parser.add_argument("--candidate-sha", required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)
    try:
        verdict, reason = evaluate(strict_json(args.required), strict_json(args.observed),
                                   args.expected_sha, args.candidate_sha)
    except (ValueError, TypeError):
        verdict, reason = "BLOCKED", "invalid JSON evidence"
    report = {"verdict": verdict, "reason": reason, "candidate_sha": args.candidate_sha,
              "scope": "declared CI jobs only", "release_authorized": False}
    output = json.dumps(report, sort_keys=True)
    print(output)
    if args.report:
        args.report.write_text(output + "\n", encoding="utf-8")
    return EXIT[verdict]


if __name__ == "__main__":
    raise SystemExit(main())
