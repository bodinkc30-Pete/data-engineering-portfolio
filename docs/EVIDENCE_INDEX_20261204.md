# Evidence register — 4 December 2026

[Evidence standard](EVIDENCE_STANDARD.md)

Eight direct public GitHub Actions UI screenshots and eight labeled actual log-view captures were collected from existing successful runs. These are not fresh cloud executions. Source commits remain linked even after evidence-only commits. No private customer/business records published.

| Project | Verified behavior | Run | Evidence | Gallery |
|---|---|---|---|---:|
| P01 SQL E-Commerce / Pawchoice | Order/SKU grain, GMV control, replay, schema drift, privacy and recovery | [47139668405](https://github.com/bodinkc30-Pete/sql-ecommerce-data-engineering/actions/runs/47139668405) | [Register](https://github.com/bodinkc30-Pete/sql-ecommerce-data-engineering/blob/main/docs/evidence/audit-20261204/EVIDENCE.md) | 7 |
| P02 Databricks / Telecom | Kafka, Spark checkpoint recovery, lag polling, Airflow publication gate | [47130734068](https://github.com/bodinkc30-Pete/databricks-lakehouse-medallion-pipeline/actions/runs/47130734068) | [Register](https://github.com/bodinkc30-Pete/databricks-lakehouse-medallion-pipeline/blob/main/docs/evidence/audit-20261204/EVIDENCE.md) | 22 |
| P03 Influencer Intelligence | Real PostgreSQL integration and stable core table counts | [46863043277](https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/actions/runs/46863043277) | [Register](https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/blob/main/docs/evidence/audit-20261204/EVIDENCE.md) | 6 |
| P04 Marketing Campaign | Payment ledger rollback, replay, recovery and synthetic financial checks | [46867041290](https://github.com/bodinkc30-Pete/marketing-campaign-data-platform/actions/runs/46867041290) | [Register](https://github.com/bodinkc30-Pete/marketing-campaign-data-platform/blob/main/docs/evidence/audit-20261204/EVIDENCE.md) | 8 |
| P05 E-Commerce Pipeline | KPI reconciliation and fail-fast source/schema/data-quality recovery | [46867067285](https://github.com/bodinkc30-Pete/ecommerce-data-pipeline/actions/runs/46867067285) | [Register](https://github.com/bodinkc30-Pete/ecommerce-data-pipeline/blob/main/docs/evidence/audit-20261204/EVIDENCE.md) | 5 |
| P06 BigQuery Enterprise | Offline replay, privacy checks and published-table hash reconciliation | [47110598226](https://github.com/bodinkc30-Pete/bigquery-enterprise-data-platform/actions/runs/47110598226) | [Register](https://github.com/bodinkc30-Pete/bigquery-enterprise-data-platform/blob/main/evidence/audit-20261204/EVIDENCE.md) | 21 |
| P07 AWS Reliability | Full regression with dbt preparation and recovery/reconciliation acceptance | [47111254816](https://github.com/bodinkc30-Pete/aws-production-data-engineering-reliability-platform/actions/runs/47111254816) | [Register](https://github.com/bodinkc30-Pete/aws-production-data-engineering-reliability-platform/blob/main/docs/maintenance/evidence-audit-20261204/EVIDENCE.md) | 16 |
| P08 Airflow + dbt | Hosted PostgreSQL/dbt integration, freshness and model reconciliation | [47110623872](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform/actions/runs/47110623872) | [Register](https://github.com/bodinkc30-Pete/airflow-dbt-ecommerce-data-platform/blob/main/docs/evidence/audit-20261204/EVIDENCE.md) | 7 |

## Remaining gaps (not certified)

- P01: Direct SQL client schema/query screenshot with synthetic inputs; fulfillment and cross-source financial reconciliation require business definitions.
- P02: Direct Spark UI, Airflow scheduler UI, multi-broker HA, integrated Hive warehouse and external alerts.
- P03: Direct PostgreSQL client schema and query results with fictional identities; detailed entity-resolution and lineage failure evidence.
- P04: Direct SQL/ledger UI evidence; original full-refresh pipeline and separate incremental ledger must not be conflated; external alert delivery unverified.
- P05: Incremental semantics, persistent run audit, direct database output screenshot and ongoing monitoring remain separate work.
- P06: Direct BigQuery query and execution-details screenshots, billing export, organization-level VPC enforcement.
- P07: Fresh authenticated AWS console/runtime/cost verification; real production alerts and HA.
- P08: Direct Airflow UI/DAG/task screenshots and fresh local Docker integration; production scheduler and external alerting.
