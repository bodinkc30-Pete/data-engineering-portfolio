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
