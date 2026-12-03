# Portfolio evidence standard

Effective 4 December 2026. Applies to all eight Data Engineering projects.

## Evidence types
- Direct UI: original program, SQL client, cloud console or GitHub Actions page. Preserve visible execution context; redact secrets and private identifiers.
- Execution log capture: actual selected test/SQL/runtime output in a labeled viewer. Link the original run, commit and log. Never present a constructed viewer as native application UI.
- Diagram or simulation: explicitly label design, synthetic scenario or modeled behavior. Not evidence of live production deployment.

## Definition of Done
1. Explain what changed, why, who executed it (including AI assistance), where and when.
2. Link source commit, reproducible commands, input scope, runtime environment and Run/Job ID.
3. Capture important before/after states, failure/error, diagnosis, fix and recovery where applicable.
4. Verify expected output, counts, reconciliation, repeatability and relevant automated tests.
5. Record limits, skipped checks, unknown results, and security/privacy review. Never invent screenshots or inflate claims.
6. Keep company/customer records and secret keys outside public Git, CI and screenshots.
7. Save proof with meaningful names, checksum and source link; update README, GitHub and portfolio.
8. Verify publication and accessibility after deployment; use LinkedIn only when connected and appropriate.

Evidence of a working lab is separate from the owner's independent practical assessment and from production readiness. Existing historical evidence is retained, not reclassified as a direct screenshot without proof.
