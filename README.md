# Bodin Krongchon - Data Engineering Portfolio

Production-style Data Engineering portfolio focused on reliable data systems, real business context, and verifiable project evidence.

## Live Portfolio

https://bodinkc30-pete.github.io/data-engineering-portfolio/

## Resume Downloads

- Thai PDF: https://bodinkc30-pete.github.io/data-engineering-portfolio/assets/resume/Bodin_Krongchon_Resume_TH.pdf
- English PDF: https://bodinkc30-pete.github.io/data-engineering-portfolio/assets/resume/Bodin_Krongchon_Resume_EN.pdf

## Contact

- Email: bodin.kc30@gmail.com
- GitHub: https://github.com/bodinkc30-Pete
- LinkedIn: https://www.linkedin.com/in/bodin-krongchon-a52831418
- LINE ID: `soul_peat`
- LINE Add Friend: https://line.me/ti/p/0fYRPVciDe


## Evidence audit — 18 September 2026

Metrics in the live site are dated evidence checkpoints, not a statement that every platform is running live. This review inspected public READMEs, tracked files, workflows, selected evidence files, and recorded hosted CI; it did not rerun private data or deploy cloud infrastructure.

| Display | Repository | Scope verified |
|---|---|---|
| 01 | [sql-ecommerce-data-engineering](https://github.com/bodinkc30-Pete/sql-ecommerce-data-engineering) | 193 tests, 4 expected private-data skips |
| 02 | [databricks-lakehouse-medallion-pipeline](https://github.com/bodinkc30-Pete/databricks-lakehouse-medallion-pipeline) | 114/114 root and Telecom tests; hosted 100,000-event synthetic lab; Databricks runtime evidence is recorded separately |
| 03 | [influencer-campaign-intelligence-pipeline](https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline) | 161 regression tests plus synthetic PostgreSQL integration |
| 04 | [marketing-campaign-data-platform](https://github.com/bodinkc30-Pete/marketing-campaign-data-platform) | recorded DQ includes 97 missing dates and 35 missing statuses; no hosted CI |
| 05 | [ecommerce-data-pipeline](https://github.com/bodinkc30-Pete/ecommerce-data-pipeline) | 105-row DQ snapshot; no Docker or hosted CI |
| 06 | [bigquery-enterprise-data-platform](https://github.com/bodinkc30-Pete/bigquery-enterprise-data-platform) | 12/12 recorded read-only runtime checks (Dec 2); 17/17 offline tests and 24/24 replay checks; no fresh cloud deployment |
| 07 | [aws-production-data-engineering-reliability-platform](https://github.com/bodinkc30-Pete/aws-production-data-engineering-reliability-platform) | 659 passed at public CI checkpoint; AWS evidence is historical |
| 08 | [airflow-dbt-ecommerce-data-platform](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform) | 371 + 37 tests and 257 dbt build results at hosted checkpoint |

Small projects remain deliberately local, source-backed ETL projects. Do not label a recorded DQ output as hosted CI. Public cloud claims are limited to the evidence and workflows actually documented in each repository.

## Evidence audit and verification standard

[All eight project evidence registers](docs/EVIDENCE_INDEX_20261204.md) | [Evidence standard](docs/EVIDENCE_STANDARD.md)

The evidence distinguishes actual UI screenshots, actual log-view captures, diagrams and simulations. All execution claims link to their original source runs. Private source data is excluded.

## Fresh native execution follow-up

[Direct native UI and SQL-client evidence for five projects](docs/NATIVE_EVIDENCE_20261204.md). Eleven additional captures from fresh isolated synthetic runs; remaining gaps are disclosed.

## Runtime follow-up

[Kafka, BigQuery and Airflow evidence and limits](docs/RUNTIME_EVIDENCE_20261204.md).

## Data engineering upgrade audit (2026-12-05)

[Audit across all eight projects and validated P05 pilot](docs/DE_UPGRADE_AUDIT_20261205.md). Five new evidence captures; no additional project or paid cloud resource.

## P04 financial engineering rollout (2026-12-05)

[Financial contract and before/after evidence](https://github.com/bodinkc30-Pete/marketing-campaign-data-platform/blob/f1fc1d903b9eb85185458a11496035ea3fa74a91/docs/evidence/engineering-upgrade-20261205/EVIDENCE.md). P04 and P05 upgraded; 114 gallery images.

## P01 SQL engineering rollout (2026-12-05)

[Source contracts, locked environment and index benchmark evidence](https://github.com/bodinkc30-Pete/sql-ecommerce-data-engineering/blob/0f670d2fae4ef690244f822763b88ec751d9fc53/docs/evidence/engineering-upgrade-20261205/EVIDENCE.md). P01, P04 and P05 upgraded; 117 gallery images.

## P03 identity engineering rollout (2026-12-05)

[Identity contracts and PostgreSQL replay evidence](https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/blob/ca86c2815953f8e44007ef53b5abf96a9c868127/evidence/engineering-upgrade-20261205/EVIDENCE.md). P01, P03, P04 and P05 upgraded; 120 gallery images.

## P02 Lakehouse engineering rollout (2026-12-05)

[Locked runtime and 100,000-event evidence](https://github.com/bodinkc30-Pete/databricks-lakehouse-medallion-pipeline/blob/7af24b9a4fa23c7165c6cb9cd66652070569d555/docs/evidence/engineering-upgrade-20261205/EVIDENCE.md). P01-P05 upgraded; 124 gallery images.

## P06 offline engineering rollout (2026-12-07)

[Financial and privacy regression evidence](https://github.com/bodinkc30-Pete/bigquery-enterprise-data-platform/blob/b5546887f7817c524a369f0786ab3484d4e48d26/evidence/engineering-upgrade-20261206/EVIDENCE.md). P01-P06 upgraded; 127 gallery images.

## P08 orchestration engineering rollout (2026-12-07)

[PostgreSQL recovery and Airflow runtime evidence](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform/blob/fe8db3d9fc26f1d1b5373f6a345e00da875ece13/docs/evidence/engineering-upgrade-20261207/EVIDENCE.md). Four additional captures; 131 gallery references. Pilot CI passed all three jobs.
