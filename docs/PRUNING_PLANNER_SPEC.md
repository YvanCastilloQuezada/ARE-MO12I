# ARE — Pruning Planner (Specification)

Status: SPECIFICATION / NOT IMPLEMENTED

## Purpose
Convert repository/file intelligence and evidence into a reviewable, risk-aware pruning proposal. The planner is advisory. It does not delete, move, rewrite, or commit files.

## Input contract
A candidate must carry:
- repository identity and snapshot identity
- normalized path (raw path retained)
- file identity/content hash where available
- classification and classification confidence
- evidence items with provenance
- direct references and inferred references separated
- static/dynamic usage caveats
- test/build/scan evidence, including scan coverage and limitations
- impact set and unresolved questions

Missing or untrusted fields remain UNKNOWN; do not fabricate defaults.

## Decision classes
- KEEP: evidence supports retaining, or risk is too high to act.
- REVIEW: evidence incomplete, conflicting, or ambiguous; no action proposed.
- CONSOLIDATE: potential duplicate/overlap identified; requires equivalence and impact analysis before choosing a canonical source.
- PRUNE_CANDIDATE: evidence suggests removal may be safe, but this is not authorization.
- QUARANTINE_CANDIDATE: suggests reversible isolation for controlled validation; not automatically executed.

A score must never override hard safety gates. Avoid opaque single-score ranking without an explainable evidence breakdown.

## Safety gates (all required before a candidate can become actionable)
1. Snapshot is complete and comparable for the declared scope.
2. Candidate identity is stable and content hash is captured.
3. Classification has evidence and is not UNKNOWN.
4. No unresolved direct reference, entrypoint, public API, plugin, generated/config/migration, or dynamic-loading risk.
5. Reference evidence distinguishes direct from inferred.
6. Impact analysis has been computed and unresolved impacts are disclosed.
7. Test/build baseline is recorded; test coverage limitations are explicit.
8. Candidate action is reversible and recovery artifact is verified.
9. Human approval is recorded with actor, time, scope, and rationale.
10. Plan is bound to snapshot/hash so stale plans are invalidated after changes.

If any gate fails, the result remains REVIEW or non-actionable candidate.

## Plan format (proposed)
Each plan is versioned and immutable:
- plan_id
- planner_version
- generated_at (timezone-aware UTC)
- source_snapshot_id(s)
- scope
- candidate_records[]
- actions[]
- blockers[]
- approvals[]
- recovery_manifest
- validation_status
- plan_hash

Each candidate/action should record:
- action type
- source path/hash
- proposed target/canonical path if consolidation
- evidence IDs
- impact summary
- risk class and reasons
- reversibility strategy
- preconditions
- postconditions
- rollback instructions

## Planner phases
1. Collect candidates (from repository intelligence; not merely unreferenced files).
2. Classify and explain each candidate.
3. Resolve evidence strength and contradictions.
4. Analyze direct/inferred references and dynamic-use risks.
5. Build dependency/impact closure.
6. Select a proposed reversible action.
7. Validate gates and produce a plan.
8. Export a human-readable report and machine-readable plan.

## Explicit prohibitions for first MVP
- No automatic deletion.
- No automatic merge or rewrite.
- No execution from a stale snapshot.
- No treating no-reference as proof of deadness.
- No treating inferred relationships as direct proof.
- No auto-approval.
- No silent skipping of unknown schema or unscanned scope.

## MVP acceptance criteria
- Input fixture corpus covers clearly safe KEEP, ambiguous REVIEW, potential duplicate CONSOLIDATE, and PRUNE_CANDIDATE with blockers.
- Deterministic output for the same inputs/configuration.
- Every recommendation links evidence and explains blockers.
- Incomplete scans and UNKNOWN classifications cannot become executable.
- Plan validation rejects stale source hashes.
- No filesystem mutation occurs during planning.
- Unit and adversarial tests cover dynamic entrypoints, public exports, plugin discovery, migrations, generated files, path aliases, symlinks, incomplete scans, conflicting evidence, and hash drift.
