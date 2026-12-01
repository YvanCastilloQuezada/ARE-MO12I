# ARE — Reversible Pruning and Recovery

Status: DESIGN / NOT IMPLEMENTED

## Principle
ARE must prove that it can recover an intervention before it is allowed to execute that intervention. A destructive action without a verified recovery path is not an allowed action.

## Recovery artifact
For each proposed action, the system must define a recovery manifest before execution. Depending on action type, the manifest may include:
- repository and source snapshot identity
- original path and content hash
- original content/backup object or verified Git blob/commit reference
- proposed operation and destination
- dependency/impact record
- pre-operation checks
- post-operation checks
- restore procedure
- recovery validation result

A hash alone is not a backup. It verifies identity/integrity but cannot restore bytes.

## Reversible operation classes
Initial MVP should support only controlled, reversible operations:
1. QUARANTINE_MOVE — move a candidate to a planner-managed quarantine area while preserving its path, hash, metadata, and recoverable original location.
2. CONSOLIDATION_PREVIEW — report proposed consolidation and produce diffs; do not merge/write in the first MVP.
3. RESTORE — restore quarantined item to original location, subject to collision checks and verification.

Deletion should remain out of scope until reversible quarantine and restore have demonstrated reliable end-to-end behavior.

## Transaction lifecycle
```
PRECHECK
  ↓
RECOVERY ARTIFACT VERIFIED
  ↓
HUMAN APPROVAL (scope-bound)
  ↓
EXECUTE REVERSIBLE ACTION
  ↓
POSTCHECK / TESTS / HASHES
  ├─ PASS → RECORD COMPLETED + EVIDENCE
  └─ FAIL → STOP + RESTORE / ROLLBACK
```

## Required protections
- Dry-run is the default.
- Action scope is explicit and bounded to a repository/snapshot.
- Verify source hash immediately before mutation.
- Prevent destination collisions; never overwrite without explicit approved policy.
- Maintain a journal with before/after state and timestamps.
- Execution is idempotent or safely detects repeated invocation.
- Interrupted actions are detected and recoverable.
- Restore is tested, not just documented.
- Any failure stops the batch; do not continue pruning other candidates.
- No action if snapshot has drifted since approval.
- Keep backups/quarantine outside the scanned source scope to avoid contaminating future scans.

## MVP acceptance criteria
- Quarantine and restore round-trip tests preserve byte hashes.
- Collision tests fail safely.
- Permission and interrupted-operation tests leave a recoverable state.
- Snapshot drift invalidates execution.
- Failure stops batch and journal records state.
- Re-running an operation cannot double-move or silently corrupt.
- Postchecks and restore tests produce evidence artifacts.

## Recovery is not optional
The planner may recommend a candidate. Execution may not proceed until the recovery artifact is created and independently verified.
