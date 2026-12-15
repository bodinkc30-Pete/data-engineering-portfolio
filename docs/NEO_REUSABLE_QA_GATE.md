# NEO Reusable QA Gate ? pilot

The deterministic Python gate checks declared job results only, with PASS=0,
FAIL=1, BLOCKED=2. Missing, skipped, cancelled, mismatched, invalid or unknown
evidence never produces PASS. A demonstrated failure in a required job takes
precedence over missing jobs when the evidence format and SHA are valid.

This is not release authorization, security certification, branch protection,
or a replacement for Independent QA. The script evaluates supplied values; it
cannot independently attest who supplied them. The pilot caller constructs
results directly from GitHub's needs context and runs the final gate with
always(), not from an uploaded or manually edited PASS document. The caller's
reviewed workflow defines required jobs. Protect workflow changes and require
review of the gate configuration before enforcing any check.

The reusable workflow checks out only the central gate source at a full SHA,
verifies the checkout, uses a read-only token and does not deploy. For future
cross-repository calls pin both the reusable workflow and gate_sha to the same
reviewed central commit; the same-repository pilot uses github.sha. The candidate
SHA is the workflow's event SHA (on pull_request this can be a merge SHA). This
does not prove artifacts were built at that SHA; artifact provenance and runtime
evidence are separate release gates.

Pilot trigger is restricted to upgrade/neo-reusable-qa. No AI call, extra local
dependency, background service, paid infrastructure or release action. The pilot
tests only the gate itself; no project is declared production-ready.

Local check (Python standard library):
    python -B -m unittest discover -s tests -p test_neo_qa_gate.py -v

Next: review hosted pilot, pin reviewed version, then integrate into one project
at a time after identifying its actual mandatory jobs. P07/P08 candidate security
and runtime blockers remain open. Do not configure GitHub required checks until
the pilot and per-project mapping are reviewed.
