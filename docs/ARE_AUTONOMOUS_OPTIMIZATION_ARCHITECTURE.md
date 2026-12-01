# ARE — Autonomous Repository Reconstruction & Optimization Architecture

**Status:** CANONICAL TARGET ARCHITECTURE / NOT YET IMPLEMENTED AS A COMPLETE PIPELINE  
**Version:** 0.1.0  
**Scope:** Universal repository optimization, independent of language, framework, or project.

## 1. Mission

ARE receives one or more local repository clones selected by the operator and performs one autonomous optimization run. It reconstructs the actual development work and functional structure, including work spread across branches, incomplete commits, uncommitted changes, parallel development, old versions, and duplicate or overlapping implementations.

ARE is not merely a code auditor, branch organizer, or pruning utility. Its primary purpose is to understand the repository's functional and developmental contents, reconstruct its structure from evidence, and optimize it safely.

ARKI/SICL is only a possible test corpus. It must not determine ARE's universal domain model or architecture.

## 2. User operating model

1. The user clones repository or repositories locally.
2. The user selects one or more clones in ARE UI.
3. The user launches **ONE OPTIMIZATION RUN**.
4. ARE performs scanning, reconstruction, analysis, planning, reversible changes, verification, and reporting without intermediate human prompts.
5. Human involvement is limited primarily to final review and exceptional unresolved cases.

The run must be autonomous, but destructive evidence loss is prohibited. ARE must preserve originals and use isolated working copies, backups, snapshots, quarantine, and transaction journals. Unknown or ambiguous cases are preserved and surfaced as exceptions rather than guessed.

## 3. Core distinctions

ARE must not equate:
- branch with topic;
- commit with functional unit;
- file with feature;
- latest timestamp with best implementation;
- absence of a reference with proof of dead code;
- file modification time with reliable creation time;
- syntactic similarity with functional equivalence;
- inferred relationship with direct evidence.

A branch may contain multiple topics. A topic may span multiple branches, commits, files, and symbols. A topic may have no clean commits. ARE must reconstruct topics from evidence and label confidence/uncertainty.

## 4. Intelligence model

### 4.1 Repository and snapshot identity
Record repository root, remotes (without leaking credentials), local branch and HEAD, tracked/untracked/ignored state, dirty status, submodules, scope, scanner/tool versions, and snapshot fingerprints. Never modify the user's original clone during the analysis stage.

### 4.2 Evidence and provenance
Preserve raw evidence, hashes, and source metadata. Distinguish DIRECT evidence from INFERRED evidence. Record timestamps with source and precision; label unknown or inferred dates explicitly. Do not invent file creation dates where Git or filesystem evidence cannot establish them.

### 4.3 File and symbol intelligence
Identify file roles and content, symbols (functions, methods, classes, interfaces, types), imports/exports, entrypoints, configuration, tests, generated code, migrations, public APIs, plugin registration, and dynamic references. Use language-specific parsers where available and conservative fallback analysis otherwise.

### 4.4 Evolution intelligence
Compare content and symbols across branches, commits, tags, and working-tree changes. Reconstruct version lineages and candidate supersession. “Newer” is a temporal fact, not a quality verdict. Quality preference must use evidence such as test outcomes, dependency reachability, API compatibility, implementation completeness, behavior, and impact.

### 4.5 Topic Intelligence Engine (TIE)
Discover themes/subthemes from semantic and structural evidence, not filenames alone. Cluster related files, symbols, diffs, tests, commits, issues (when available locally), and dependency relationships. Topics must be explainable: each membership has supporting evidence, confidence, and alternatives. Topics can overlap and may form a graph rather than a strict tree.

For uncommitted development spanning many unrelated changes, reconstruct candidate work units even if commits are missing. Do not claim exact chronological sequencing without evidence.

### 4.6 Function/Capability Intelligence
Reconstruct functional units and their implementation variants. Track where each capability appears, its dependencies, interfaces, tests, lifecycle, and version lineage. Distinguish implementation, test, documentation, generated artifact, configuration, and unknown roles.

### 4.7 Similarity and redundancy
Detect exact duplicates, near duplicates, structurally similar code, overlapping behavior, competing implementations, and complementary pieces. Similarity is only a signal: consolidation proposals require functional/behavioral and dependency evidence.

### 4.8 Impact Intelligence
Trace callers, imports, exports, API contracts, runtime entrypoints, configuration, tests, dynamic mechanisms, and cross-repository dependencies. Missing or uncertain graph coverage blocks confident prune decisions.

## 5. Engines and orchestration

- **Repository Scanner:** inventory, scope, hashes, metadata, working-tree state.
- **Evidence/Graph Intelligence (MO-12G):** capability/evidence graph and relationship queries.
- **Evidence & Lifecycle (MO-12I):** provenance, comparability, lifecycle, conservative deltas.
- **Evolution Engine:** branch/commit/tag and implementation lineage.
- **Topic Intelligence Engine:** theme and subtheme discovery/reconstruction.
- **Function Intelligence Engine:** symbols, capabilities, implementation variants.
- **Similarity Engine:** duplicates, overlap, alternative and complementary implementations.
- **Impact Engine:** dependency closure, risk and impact.
- **Optimization Planner:** action selection and plan generation.
- **Recovery/Transaction Engine:** snapshots, quarantine, restore, journal.
- **Verification Engine:** tests, builds, static checks, hashes, postconditions.
- **ARE Orchestrator:** runs the workflow, handles retries, failures, fallback strategies, gates, and final packaging.
- **ARE UI:** run setup, live observability, reconstructed topic tree, decisions/evidence, exceptions, and final results.

Do not duplicate MO-12G or MO-12I responsibilities. New engines consume their outputs through validated interfaces.

## 6. One-run pipeline

1. Register selected clone(s), establish scope, and capture baseline snapshot.
2. Inventory branches, tags, commits, working tree, files, symbols, metadata, and hashes.
3. Collect and normalize evidence while retaining raw sources.
4. Analyze repository structure, entrypoints, APIs, configuration, tests, and dependencies.
5. Reconstruct branch/file/symbol evolution and version lineages.
6. Discover themes and subthemes; assign files/symbols/commits with confidence and provenance.
7. Reconstruct capabilities and competing/complementary implementations.
8. Detect duplicate, obsolete, incomplete, orphaned, conflicting, and recoverable candidates.
9. Build impact closures and identify blind spots.
10. Generate an evidence-based optimization tree and proposed action plan.
11. Create recovery artifacts and transaction journal before any modification.
12. Execute eligible reversible actions inside isolated working copies; preserve the original clone and raw evidence.
13. Run post-change tests/builds/scans, compare hashes, verify pre/postconditions, and evaluate regressions.
14. On failure, stop the affected transaction and attempt verified rollback; do not hide failures.
15. Produce final report, optimized working copy, topic/capability tree, recovery package, and unresolved exceptions.

## 7. Optimization action vocabulary

Planner actions should include, at minimum:
- KEEP
- RELOCATE (only with verified reference/path updates)
- CONSOLIDATE_PREVIEW
- CONSOLIDATE (execution only when safe, backed up, and verified)
- REPLACE_WITH (explicit lineage and compatibility checks)
- RECOVER
- QUARANTINE
- REVIEW
- BLOCKED

Deletion is not the default optimization action. The MVP uses quarantine and verified restore; irreversible deletion is outside autonomous runs.

## 8. Autonomy and safety contract

Autonomous by default for non-destructive analysis and reversible actions. The system does not ask the human to approve every scan, classification, comparison, plan, backup, or test.

Safety gates are machine-enforced:
- incomplete scans or unknown scope are not treated as complete;
- confidence and evidence thresholds are action-specific;
- direct and inferred evidence remain separate;
- dynamic entrypoints, plugins, public APIs, generated code, migrations, reflection, runtime loading, and configuration are risk flags;
- no change without a verified recovery artifact;
- no execution against a stale snapshot or changed hash;
- isolated working copy and bounded scope;
- journaled/idempotent transactions;
- postconditions and verification required;
- rollback must itself be verified;
- unresolved cases become exceptions, never silent green;
- human final review is a delivery stage, not a series of mid-run interruptions.

## 9. Topic tree and optimization tree

The Topic Intelligence Engine discovers the repository's own structure. ARE must not force a predetermined module taxonomy.

The reconstructed topic graph may be rendered as a tree for navigation, but the underlying model must support cross-links, overlaps, dependencies, multiple parent relationships, confidence, and alternative clusterings.

Each topic record should include:
- stable topic ID and generated label;
- intent/summary;
- files and symbols;
- related commits/branches/tags;
- evidence links and provenance;
- confidence and alternative grouping;
- versions/lineage;
- dependencies and impacts;
- tests and coverage caveats;
- candidate optimization actions;
- current state and unresolved questions.

The optimization tree is generated only after reconstruction and analysis.

## 10. Minimum data contracts (proposed)

**RunManifest:** run_id, ARE version, start/end timestamps, repositories, scope, snapshot identifiers, scanner/tool versions, config fingerprints, status, exception summary.

**RepositorySnapshot:** repository identity, local root reference, remotes, branches, HEAD, dirty state, file/symbol inventory, hashes, coverage, scan completeness.

**EvidenceRecord:** evidence_id, source, source_type, timestamp/value precision, provenance, direct/inferred flag, content/hash, confidence, scope.

**Topic:** topic_id, label, description, member files/symbols/commits, membership evidence, confidence, alternatives, lineage, relations, risk, status.

**Capability:** capability_id, behavior, implementations, version lineage, dependencies, interface, tests, coverage, confidence.

**OptimizationAction:** action_id, type, targets, evidence, rationale, impact, risk, confidence, preconditions, postconditions, recovery reference, status.

**RecoveryArtifact:** artifact_id, source snapshot, paths/hashes, backup location/reference, restoration procedure, verification, transaction state.

**RunReport:** baseline and final snapshots, discovered topics/capabilities, optimization actions, results, tests, rollbacks, unresolved exceptions, reproducibility instructions.

These contracts are targets, not claims that they already exist in the current code.

## 11. MVP sequence

**MVP-1 — Reconstruction-only run (first functional milestone):**
- Scan a local clone and branch refs without modifying it.
- Inventory files, symbols, dates with provenance, commits, and working-tree changes.
- Produce a branch/topic map.
- Discover themes from mixed changes and uncommitted work.
- Link themes to files, symbols, commits, tests, and dependencies.
- Build a topic graph and renderable tree.
- Export deterministic JSON plus human-readable report.
- Provide a fixture corpus for clean commits, mixed branches, dirty working tree, duplicate implementations, incomplete scans, dynamic references, and ambiguous clusters.

**MVP-2 — Optimization plan:**
- Add function/capability comparison, redundancy, impact closure, action proposals, blockers, and risk.
- Export immutable plans tied to source snapshot and hashes.

**MVP-3 — Reversible optimization:**
- Verified backup, quarantine, safe consolidation/replacement in isolated workspace, transaction journal, and restore.

**MVP-4 — Autonomous verified run:**
- Orchestrate the entire workflow in one user-started run with bounded retries, failure recovery, post-verification, and final report.

## 12. Acceptance criteria for MVP-1

- One or multiple repositories can be selected and independently identified.
- Dirty working-tree work is captured as evidence without being silently overwritten.
- Branches are analyzed independently and compared against other refs.
- Mixed branches can produce multiple explainable topic clusters.
- Topics can span branches/files/symbols/commits.
- Missing commits do not prevent reconstruction, but reduce chronological certainty.
- Creation dates are not fabricated; date sources and confidence are displayed.
- Each cluster membership is traceable to evidence and confidence.
- Ambiguous cases remain REVIEW/UNKNOWN with alternatives.
- The graph/tree is reproducible for the same snapshot and configuration.
- Original clones are not mutated during MVP-1.
- Tests cover adversarial and ambiguous cases.
- No metric is labeled PASS without execution evidence.

## 13. UI requirements

ARE UI should expose:
- clone/repository selection and scope;
- one **RUN OPTIMIZATION** action;
- run progress and current engine stage;
- pause/stop only at safe checkpoints;
- discovered topic graph/tree and cross-links;
- branch/version lineage;
- candidate optimization actions with rationale, evidence, risk, confidence;
- test/build/verification results;
- exceptions and unknowns;
- recovery/rollback status;
- final report and export.

The UI is a control/observability layer; it must not require manual orchestration of engines.

## 14. Current status and truthfulness

This document defines the target architecture. It does not assert implementation, integration, UI completion, autonomous execution, or test success.

Before coding, the actual ARE core repository and UI locations must be confirmed. Do not implement these responsibilities inside MO-12I simply because that repository is currently available. MO-12I remains evidence/lifecycle infrastructure.
