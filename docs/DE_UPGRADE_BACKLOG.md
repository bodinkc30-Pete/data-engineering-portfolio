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
