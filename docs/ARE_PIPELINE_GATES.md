# ARE — End-to-End Pipeline and Release Gates

Status: TARGET PIPELINE / NOT YET DEMONSTRATED

## Pipeline
1. Repository registration and scope declaration.
2. Snapshot ingestion, provenance and hash manifest.
3. Evidence graph ingestion/adaptation.
4. Comparability and coverage checks.
5. File/repository intelligence and classification.
6. Reference/dependency/redundancy analysis.
7. Impact closure.
8. Pruning plan generation.
9. Plan review and human authorization.
10. Recovery artifact creation and verification.
11. Reversible execution (initially quarantine only).
12. Post-execution scan, tests, hash and impact validation.
13. Restore/rollback capability if any postcheck fails.
14. Final evidence package and project handoff.

## Gates
- G0 Scope: repository identity and target scope explicit.
- G1 Evidence: raw sources preserved; provenance and hashes available.
- G2 Comparable: baselines are compatible; otherwise no delta.
- G3 Coverage: incomplete/unknown coverage explicitly blocks action.
- G4 Intelligence: classifications and relations carry provenance and confidence.
- G5 Impact: direct, inferred and unresolved impacts distinguished.
- G6 Plan: immutable plan bound to snapshot hashes.
- G7 Approval: human approval is explicit and scoped.
- G8 Recovery: restore artifact is verified.
- G9 Execution: reversible action with journal.
- G10 Verification: post-change scan/tests and evidence captured.
- G11 Closure: report, decision log, recovery references, and handoff are saved.

## Pipeline completion definition
ARE is not considered end-to-end demonstrated until a repeatable test fixture runs from ingestion through plan, approval simulation, quarantine, postchecks, restore, and final evidence report without manual hidden steps. Tests must prove failure behavior, not only successful paths.

## Evidence package
Every completed run should export:
- run manifest and tool versions
- repositories/scopes and snapshot IDs
- input source hashes
- comparability and coverage result
- classification and candidate decisions
- evidence and impact links
- plan and approval record
- action journal
- before/after hashes and test outcomes
- rollback/restore outcome
- limitations and unknowns
- final status and reproducible instructions

## Status rule
No stage may be marked PASS merely because the next stage exists. PASS requires executable evidence for the stage and its gates. Missing evidence means PENDING/UNKNOWN, not GREEN.
