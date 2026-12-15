# NEO Data Engineering CI/CD Standard ? 2026-12-14

Status: adopted as a local engineering candidate, not deployed. Based on the supplied DevOps CI/CD reference (build, test, scan, container, deploy, monitor), adapted to data workloads. Do not duplicate existing pipelines.

## Gates and acceptance
1. PR/source: scoped changes, protected main, peer review, minimal permissions, no secrets.
2. CI: declared Python runtime, dependency locks where practical, syntax/lint, regression and data contract tests.
3. Security: secret/PII checks, dependency and applicable IaC/container vulnerability scans; record severity and exceptions. Pin third-party actions to reviewed full commit SHAs.
4. Build: reproducible package/image where needed; immutable commit/digest; avoid mutable latest.
5. Staging: synthetic or authorized sanitized data; isolated dev/test; verify schema, row counts, reconciliation, freshness, idempotency, failure and recovery.
6. Release: promote the same validated artifact; explicit environment approval and least-privilege OIDC. No production deployment by default.
7. Observe: structured logs, run ID, duration, volume, failure stage, metrics, SLOs and alerts; test notification without sending production alerts.
8. Recover: documented rollback or forward recovery; preserve data and checkpoints; verify replay/backfill and reconciliation. Rolling, blue-green or canary only when architecture supports them.

## Repository rollout
| Project | Existing or planned focus | Next acceptance |
|---|---|---|
| P01 | SQL quality/recovery and CI | Verify full recovery, integrity and release gates |
| P02 | Lakehouse CI, 121 local tests in candidate | All 16 exported notebooks compiled in CI; candidate branch CI; no new cluster |
| P03 | Python 3.14 CI and PII checks | Identity regression, secret/PII and safe publication |
| P04 | Financial reconciliation and ledger recovery | Financial gate and synthetic rollback evidence |
| P05 | Versioned synthetic publication | Immutable artifact and atomic rollback tests |
| P06 | BigQuery/dbt/Terraform | Offline plan policy, security evidence; cloud only when approved |
| P07 | AWS Terraform, OIDC, governance, reliability | Manual hosted Terraform security pilot, no AWS authentication, then evaluate findings |
| P08 | Airflow/dbt CI, Docker smoke, GHCR provenance | Manual hosted image security pilot without push; later gate the exact promoted digest after successful hosted validation |

## Resource and publication policy
Use existing tooling on ROG; no SonarQube server, local Kubernetes, additional Docker daemon, new startup task, large models or paid EKS. Heavy builds/scans use GitHub-hosted runners only after scope and applicable quota review. Keep public reports synthetic and sanitized. Do not label an unexecuted workflow as passed. Manual pilots do not yet enforce release blocking. Production and external deployment are separate approval boundaries.

Sources: user-supplied CI/CD reference; inspected existing repository workflows; GitHub secure use reference https://docs.github.com/en/actions/reference/security/secure-use ; Trivy action v0.36.0 https://github.com/aquasecurity/trivy-action/releases/tag/v0.36.0 .

## Hosted validation ? 14 December 2026

| Project | Actual hosted outcome | Next acceptance |
|---|---|---|
| P02 | [CI passed, run 49291287682](https://github.com/bodinkc30-Pete/databricks-lakehouse-medallion-pipeline/actions/runs/49291287682): 97 Lakehouse and 24 Telecom tests; lint, formatting and notebook compilation passed | [PR #7](https://github.com/bodinkc30-Pete/databricks-lakehouse-medallion-pipeline/pull/7) open; verify PR checks before merging |
| P07 | [Initial Terraform scan](https://github.com/bodinkc30-Pete/aws-production-data-engineering-reliability-platform/actions/runs/49291309633): six HIGH findings; [re-scan](https://github.com/bodinkc30-Pete/aws-production-data-engineering-reliability-platform/actions/runs/49291764569): two HIGH findings, both AWS-0132 | Four recovery-bucket public-access checks resolved in candidate b432077; 35 local selected tests passed. Review KMS key ownership, IAM, restore, migration and cost; no apply |
| P08 | [Image build succeeded; scan failed](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform/actions/runs/49291329992): 397 HIGH and 30 CRITICAL findings summed across report targets (not distinct CVEs) | Triage by package, fixed version and runtime compatibility; rebuild and scan exact release digest before promotion |

Security findings are static IaC/image findings, not proof of exploitation or live cloud exposure. P07 and P08 security pilots remain blocking; no suppressions or lowered thresholds. No Docker image was pushed by the security pilots, no AWS resources were created or modified, no new local software was installed, and no paid deployment was executed. The public main branches are not modified by this candidate update. Raw reports retained locally; published links refer to actual hosted runs. Do not advertise full security compliance or production deployment.

## Security hardening follow-up ? 14 December 2026

P02 PR #7 merged; [main CI](https://github.com/bodinkc30-Pete/databricks-lakehouse-medallion-pipeline/actions/runs/49292308845) succeeded. P07 [existing-key SSE-KMS candidate scan](https://github.com/bodinkc30-Pete/aws-production-data-engineering-reliability-platform/actions/runs/49293248234) passed with zero HIGH/CRITICAL findings in the scanned scope. 38 selected local tests and Terraform format passed. No provider validation or live KMS/key-policy, role, migration or backup/restore test was executed; candidate remains unmerged. P08 [targeted Debian patch candidate](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform/actions/runs/49293362869) passed 41 selected local contract tests; hosted image build/import smoke/rescan were in progress at this checkpoint. Do not promote until results and remaining findings are reviewed. No live AWS changes or local tool installs.

P08 final targeted patch result: [hosted run 49293362869](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform/actions/runs/49293362869) completed. Build and runtime imports passed, scan blocked promotion. Report entries decreased from HIGH 397 / CRITICAL 30 to HIGH 381 / CRITICAL 17; Debian entries 281 to 252; Python findings unchanged. No severity suppression, release or deployment. Full runtime integration and remaining package remediation outstanding.

## Reusable deterministic QA gate pilot

See [NEO Reusable QA Gate](NEO_REUSABLE_QA_GATE.md). Pilot validates declared CI job results only; hosted pilot and per-project integration must be independently verified before required checks. No release authorization.
