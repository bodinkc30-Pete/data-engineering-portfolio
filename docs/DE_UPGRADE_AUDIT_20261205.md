# Eight-project engineering upgrade audit — 5 December 2026

Source plan: DATA_ENGINEERING_UPGRADE_PLAN.md. No ninth project, no paid resources, no employer data. Audit of tracked source trees, representative Python/SQL orchestration code, README, dependency/CI configuration, local Git status and latest GitHub Actions. Not a line-by-line security review or fresh runtime for all repositories. All eight local checked worktrees clean at audit and all eight baseline CI runs green. P05 is the only upgraded project.

| Project / audited baseline | Existing architecture / observed gap | Proposed upgrade (only if justified) | Acceptance and rollback |
|---|---|---|---|
| P01 cac4a13 | SQLite SQL pipeline + separate private Pawchoice adapter; unpinned root requirements; Demo/Hybrid boundary | uv lock scoped to Python, Ruff gradually, pytest compatibility; profile before optional Polars | Existing Demo tests and hash replay, private-data exclusion; use separate worktree and revert scoped config |
| P02 738b4ca | Spark/Kafka/Hive/HDFS and hosted Telecom E2E; local Kafka screenshot verified lag 0 EMPTY; no distributed Cloudera benchmark | Split dependency locks per lab; preserve JVM/Spark connector compatibility; measure Spark separately | Reconcile aggregates, checkpoint replay and Kafka lag; revert lab lock, keep Spark architecture |
| P03 dcbfdc7 | PostgreSQL staged master data and integration fixture; pytest.ini/requirements-dev; identity contracts | Scoped uv and lint on Python staging; expand identity/DQ regression only after profiling | Same golden IDs, row counts and fingerprints, PostgreSQL replay; rollback branch, no company DB |
| P04 2120301 | Pandas Excel full refresh and separate incremental payment ledger | uv/Ruff/pytest; compare transformation only if finance rules equivalent | Exact satang, reject/rollback/recovery and source hashes; preserve legacy and ledger paths |
| P05 8bc3c3d -> 45c81d1 | Pandas/Excel/SQLite; legacy lock exposes partial CSV publication | Completed pilot: uv, Ruff, pytest, optional Polars/PyArrow benchmark, versioned synthetic publication | 9 pytest locally, 24 benchmark observations equal, four hosted jobs passed; revert two pilot commits if necessary, no database migration |
| P06 c3c4f2d | BigQuery SQL/dbt/Terraform and offline Python replay; read-only metadata returned nine datasets; Console executed plan/billing evidence open | Lock Python replay dependencies only; SQL/query analysis within free authorization, no Polars replacement | Existing hashes and 24/24 offline checks; revert Python config; no cloud changes |
| P07 e986b10 | AWS SQL/Python/Terraform reliability; broad regression and existing dbt artifacts; fresh AWS authentication 0/4 | Inventory dependencies by subsystem and introduce gates incrementally; no global rewrite | Existing 640-test checkpoint plus hosted CI; revert one subsystem; no cloud deployment without access |
| P08 3324532 | PostgreSQL/Airflow/dbt Docker, existing pyproject Ruff and pytest configs; Docker stopped; isolated DBT_POSTGRES_PASSWORD setting absent; old local exit -11 not resolved | Reuse existing lint/test configuration; isolate runtime recovery first; do not change freshness threshold | 13 DAG tasks, freshness, task logs and recovery; use existing isolated stack and preserve failed run |

## Pilot evidence and decisions

- Source commit 45c81d1, validated pilot hosted CI run 47402642266 (four jobs). The earlier direct CI screenshot is run 47400675246 at 903d465.
- Original Pandas/Excel/SQLite remains; Polars is optional and separate. 100k/1M CSV/Parquet measurements (three repeats, 24 observations); no 10M or Spark benchmark in this pilot.
- Legacy runner still has partial-publication boundary on database lock. The new single-writer synthetic versioned lab preserves the prior publication and verifies linked recovery; not a production migration or distributed transaction.
- Do not roll out tools across all repos indiscriminately. Next candidate P04 after reviewing its exact money/date rules, then P01/P03. P06/P07/P08 cloud/runtime gaps are separate.


[Engineering before/after](https://github.com/bodinkc30-Pete/ecommerce-data-pipeline/blob/45c81d1781d9a12908654cfb5c6edb8e5ead6c8e/docs/evidence/engineering-pilot-20261205/EVIDENCE.md) | [Benchmark](https://github.com/bodinkc30-Pete/ecommerce-data-pipeline/blob/45c81d1781d9a12908654cfb5c6edb8e5ead6c8e/benchmarks/benchmark_report.md) | [Reliability](https://github.com/bodinkc30-Pete/ecommerce-data-pipeline/blob/45c81d1781d9a12908654cfb5c6edb8e5ead6c8e/docs/evidence/engineering-pilot-20261205/RELIABILITY.md) | [Pilot CI](https://github.com/bodinkc30-Pete/ecommerce-data-pipeline/actions/runs/47402642266)

## P04 rollout — 5 December 2026

P04 completed locked Python 3.12 engineering environment, Ruff lint/format, 24 tests (14 original + 10 financial contracts), identical full-refresh metrics and normalized ledger results. Baseline 2120301 -> f1fc1d903b9eb85185458a11496035ea3fa74a91. Pilot CI passed both jobs: https://github.com/bodinkc30-Pete/marketing-campaign-data-platform/actions/runs/47473352065. Two actual log-view captures. No engine migration; no controlled CPU/RAM benchmark. Exact money guarantees apply to separate ledger only; two F401 exceptions retained. P04 and P05 now upgraded; earlier audit remains historical. [P04 evidence](https://github.com/bodinkc30-Pete/marketing-campaign-data-platform/blob/f1fc1d903b9eb85185458a11496035ea3fa74a91/docs/evidence/engineering-upgrade-20261205/EVIDENCE.md).

## P01 rollout — 5 December 2026

P01 completed locked Python 3.12 environment, scoped Pawchoice formatting, 189 core passes and 4 expected skips plus 20 adapter passes (7 additional cases). Four business output SHA-256 hashes matched exactly; Demo DQ zero critical/error/warning; 49 original tracked Python ASTs equivalent. Baseline cac4a13 -> 0f670d2fae4ef690244f822763b88ec751d9fc53. Pilot CI: https://github.com/bodinkc30-Pete/sql-ecommerce-data-engineering/actions/runs/47476084092. Three actual log-view captures. Existing composite index benchmark reverified on 100k orders and 100k payments with query parity; no new production index or engine change. No private workbook or key used. P01, P04 and P05 upgraded; original audit historical. [P01 evidence](https://github.com/bodinkc30-Pete/sql-ecommerce-data-engineering/blob/0f670d2fae4ef690244f822763b88ec751d9fc53/docs/evidence/engineering-upgrade-20261205/EVIDENCE.md).

## P03 rollout ? 5 December 2026

P03: 161 baseline tests, 170 final passes, nine new contracts and one missing-review-provenance bug fixed. Python 3.14 locked, scoped Ruff exceptions retained, AST parity 65/65 before intentional fix. Native PostgreSQL 18 isolated replay: nine synthetic tables, matching fingerprint and unchanged counts. Pilot and main CI passed: https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/actions/runs/47478387458 and https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/actions/runs/47502852414. Three browser log captures; no company data, no performance claim. [Evidence](https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/blob/ca86c2815953f8e44007ef53b5abf96a9c868127/evidence/engineering-upgrade-20261205/EVIDENCE.md). Four of eight projects upgraded.

## P02 rollout ? 5 December 2026

P02: 106 baseline and 114 final local tests, eight new Telecom contracts, lag threshold validation fix. Two Python 3.12 locks, 44/44 AST parity before intentional fix, scoped lint exceptions. Three branch and three main workflows passed. Hosted Linux Kafka-Spark-Airflow published 100,000 synthetic events from 100,002 messages; replay equal, durable sink lag zero. Four new captures: three browser log viewers and one native GitHub Actions page. No new Databricks execution or performance improvement claim. [Evidence](https://github.com/bodinkc30-Pete/databricks-lakehouse-medallion-pipeline/blob/7af24b9a4fa23c7165c6cb9cd66652070569d555/docs/evidence/engineering-upgrade-20261205/EVIDENCE.md). Five of eight projects upgraded.

## P06 rollout - 7 December 2026

P06: 8 to 17 offline tests, five validator defects fixed; replay 24/24, 24,890 synthetic rows, 10 unchanged CSV hashes. Locked Python 3.12; Ruff E7/E9/F zero findings. Pilot and main CI passed (47781486850, 47783072077). Two actual browser log captures and one native GitHub Actions capture. Historical Phase 24 Pub/Sub/Dataflow runtime (18 checks) and Phase 21 IAM (16 checks) reviewed; not fresh cloud runs. No new cloud resources. [Evidence](https://github.com/bodinkc30-Pete/bigquery-enterprise-data-platform/blob/b5546887f7817c524a369f0786ab3484d4e48d26/evidence/engineering-upgrade-20261206/EVIDENCE.md). Six of eight upgraded.

## P08 rollout - 7 December 2026

371 unit/static and 37 integration/failure tests; dbt 224 tests, 33 executions and eight freshness checks passed. Isolated PostgreSQL recovery on Windows and Linux with role-denial tests. Pilot CI 47827066541 passed all three jobs and 13 Airflow tasks. Four actual screenshots (three log viewers and one native GitHub Actions capture). No fresh local Airflow UI or full-cluster disaster recovery claim. [Evidence](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform/blob/fe8db3d9fc26f1d1b5373f6a345e00da875ece13/docs/evidence/engineering-upgrade-20261207/EVIDENCE.md).
