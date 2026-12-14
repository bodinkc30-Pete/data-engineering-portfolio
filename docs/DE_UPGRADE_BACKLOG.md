# Engineering upgrade backlog — 2026-12-06
Status: P01-P05 engineering upgrades published; 124 gallery references. P02 main CI all three workflows passed; Pages run 47547943995 succeeded, new JS and four image URLs verified HTTP 200. Deferred items do not block offline upgrades.

| ID | Deferred work | Acceptance / dependency |
|---|---|---|
| P01 | Review optional native UI captures and four expected test skips | Preserve demo/private adapter boundary; no company data |
| P02 | Fresh native Spark, Airflow and Databricks captures; visual gallery review; comparative performance benchmark only if justified | Existing CI and native historical evidence retained; no fresh paid cluster |
| P03 | Visual gallery review; native PostgreSQL capture optional | Existing PostgreSQL replay and CI retained |
| P04 | Native runtime UI; legacy full-refresh limitations and external alerts | Distinguish full refresh from separate ledger; no production guarantees |
| P05 | Legacy partial publication limitation; optional production migration design | Preserve original runner; versioned synthetic lab is separate |
| P06 | BigQuery Console / query execution details, billing export and org-level security verification | Read-only authorized access; no paid queries or resources without permission |
| P07 | AWS Console, CloudWatch and authentication | No new deployment or cost; local tests first |
| P08 | Docker runtime, DAG graph, task logs, freshness and recovery | Isolated stack, existing credentials only; do not weaken freshness |
| ALL | Final visual/privacy/CI audit, candidate explanation and LinkedIn update | Verify all eight repos; no unsupported experience claims |

Prioritize P06 offline replay, P07 offline validation and P08 available runtime. Return to deferred work after these. Record actual evidence before closing each item.

## Interview readiness gaps (2026-12-07, user-provided JD mapping)

| Target | Project | Acceptance |
|---|---|---|
| Pipeline operations | P07/P08 | Demonstrate structured logs, retry, rerun, backfill, alert and incident runbook with injected failure and recovery |
| Sun Vending | P07 | Inspect existing Glue-S3-Redshift chain; offline integration tests first; real AWS execution only with authorization |
| AIS / Entronica / KTC | P02/P06 | Reuse verified Kafka 100k replay; inspect Pub/Sub only if needed; no duplicate work |
| Dplus | P01/P08 | Backup and restore isolated database, compare counts and hashes, test allowed and denied roles |
| GoPomelo / Dexian | P06/P07 | Terraform validation, CI gates, least privilege IAM and secret handling; no credentials published |
| Entronica / Amaris / Dexian | All | Practice 90-second English project explanation; assess actual candidate performance |

Mappings supplied by user, not independently verified against current vacancies. Record real screenshots and distinguish local simulations from cloud executions.

## P06 follow-up - 7 December 2026

Offline upgrade passed and published to source main. Historical Pub/Sub/Dataflow 18/18 and IAM 16/16 accepted as existing evidence; no duplicate deployment. Defer Secret Manager/WIF verification, narrower streaming subscriber permissions, billing export, organization-level enforcement, fresh native console capture, and Node.js 20 action-version maintenance (two nonblocking CI warnings).

## P08 follow-up - 7 December 2026

Hosted pilot Docker/Airflow, dbt freshness and integration, and isolated PostgreSQL backup/restore passed. Defer fresh native local DAG Graph/task log UI capture, full-cluster recovery and production recovery SLA validation. Existing Docker image dependency configuration retained.

## NEO CI/CD standard ? 14 December 2026

See [NEO CI/CD Standard](NEO_CICD_STANDARD.md). P02 local 121/121 tests; P07 Terraform and P08 container security candidates. Hosted checks and release integration remain pending until verified. Prior published evidence and deferred items are retained.

## Hosted CI/CD follow-up ? 14 December 2026

See the hosted validation section of [NEO CI/CD Standard](NEO_CICD_STANDARD.md). P02 hosted CI passed; PR #7 open. P07 reduced six HIGH Terraform findings to two (KMS review required); P08 image built but security scan blocked (427 report entries across targets, not unique CVEs). Both security pilots remain unmerged and must not be bypassed. Existing deferred work retained.

## Security hardening checkpoint ? 14 December 2026

P02 merged/main CI passed. P07 KMS candidate hosted static scan passed; provider validation and authorized runtime/migration acceptance outstanding. P08 targeted patch candidate pushed; rescan outcome not yet established at this checkpoint. See NEO_CICD_STANDARD.md. Main and production release gates remain unchanged for P07/P08.

P08 final targeted patch result: [hosted run 49293362869](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform/actions/runs/49293362869) completed. Build and runtime imports passed, scan blocked promotion. Report entries decreased from HIGH 397 / CRITICAL 30 to HIGH 381 / CRITICAL 17; Debian entries 281 to 252; Python findings unchanged. No severity suppression, release or deployment. Full runtime integration and remaining package remediation outstanding.
