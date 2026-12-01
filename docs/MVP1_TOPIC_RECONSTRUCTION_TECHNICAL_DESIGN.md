# ARE MVP-1 — Technical Design: Repository Snapshot & Topic Reconstruction

**Status:** IMPLEMENTATION DESIGN / NOT IMPLEMENTED  
**Version:** 0.1.0  
**Depends on:** `ARE_AUTONOMOUS_OPTIMIZATION_ARCHITECTURE.md`, `TOPIC_RECONSTRUCTION_FIXTURE_CONTRACT.md`

## 1. MVP-1 boundary

MVP-1 is reconstruction-only. It must not edit, move, delete, rename, clean, reset, checkout, or otherwise mutate the selected repository clone. Its only outputs are a run directory and reports outside the scanned repository.

The minimum useful output is not a generic inventory. It is a **traceable topic reconstruction**.

## 2. Proposed package layout

The implementation repository location is not yet confirmed; this is a proposed module layout, not an instruction to add files here.

```
are/
  snapshot/
    repository.py
    refs.py
    worktree.py
    inventory.py
    dates.py
    hashes.py
  analysis/
    parsers/
    symbols.py
    imports.py
    diff_features.py
    semantic_features.py
    similarity.py
  topics/
    feature_vector.py
    candidate_edges.py
    clustering.py
    membership.py
    alternatives.py
    explain.py
  graph/
    schema.py
    builder.py
    export.py
  report/
    json_report.py
    markdown_report.py
  run/
    manifest.py
    orchestrator.py
    stages.py
  cli/
    run.py
tests/
  fixtures/
```

Parser/analysis capability should be plugin-based. MVP-1 should support a useful set of common languages using parsers where feasible, with a conservative fallback that reports limited coverage. The fallback must never imply semantic completeness.

## 3. Snapshot capture

For each repository:
- canonical root identity (path kept local/private; report may redact);
- detected VCS and Git version;
- remotes with credentials removed;
- HEAD, active branch, all local branches, tags;
- remote-tracking refs available locally (do not fetch unless the run policy explicitly allows network access);
- commit graph and timestamps (author and committer time kept distinct);
- staged, unstaged, untracked, ignored state and diff summaries;
- file inventory with path, type, size, hash, permissions, symlink target metadata, and source state;
- submodules and nested repositories recorded as separate scopes;
- snapshot fingerprint computed from normalized scope and collected identities.

Do not switch branches during scanning. Inspect all available refs using read-only Git operations. Capture dirty changes without altering the worktree. For potentially sensitive files, store content hashes and classification metadata; report content only when necessary and under configured local privacy policy.

## 4. Date provenance

Each date is a typed record, not a naked timestamp:
- `value`
- `kind`: filesystem_mtime, filesystem_ctime, git_author_date, git_committer_date, inferred_first_seen, inferred_origin, other
- `source`
- `precision`
- `confidence`
- `timezone` (if known)
- `is_inferred`

ARE must not equate ctime with creation time on Unix. Git author dates can be rewritten and do not prove filesystem creation. Date comparisons should support timezone normalization and preserve original values.

## 5. Feature evidence for topic discovery

Topic clustering must combine multiple independent feature families:

### A. Structural
- directories and path components (weak feature);
- package/module boundaries;
- import graph and symbol calls where parsable;
- ownership of interfaces/types;
- test-to-code associations.

### B. Semantic
- normalized symbol names and docstrings/comments;
- code-level descriptions from static analysis;
- embedding/semantic similarity, if used, with model/version recorded;
- README/docs/issue text when present in selected evidence.

### C. Evolution
- commit messages and diff summaries;
- co-change patterns;
- branch divergence and ancestry;
- symbol-level addition/modification/removal across refs;
- patch similarity and rename/copy signals.

### D. Functional
- entrypoint/API route/test coverage;
- function signatures and call relations;
- behavior-oriented test names and assertions;
- configuration and registration signals.

### E. Similarity/contrast
- exact and near-duplicate functions;
- semantic overlap;
- contradictory implementations;
- complementary implementations sharing an interface.

No single feature family is sufficient to establish a topic. Filenames, branch names, commit messages, and embeddings are weak signals individually.

## 6. Candidate topic relation graph

Before clustering, build a weighted evidence graph of candidate members (files, symbols, commits, tests, configs) and candidate relationships.

Relationship labels should include:
- same_behavior_candidate
- co_change
- symbol_reference
- import_dependency
- test_for
- implements_interface
- same_lineage
- semantic_similarity
- complementary_candidate
- conflicting_candidate
- same_path_context

Each edge carries source evidence, direct/inferred classification, feature contribution, and confidence. Avoid collapsing edge types into one unexplained similarity score.

## 7. Clustering strategy

Use a two-stage approach:

1. **Candidate generation:** create bounded candidate edges using cheap signals (symbols, imports, commit co-change, test associations, semantic feature similarity). Preserve disconnected members as singletons.
2. **Topic proposals:** produce topic clusters with overlapping membership allowed. Avoid forced single-parent assignment.

MVP-1 should favor explainable clustering over an opaque global score. The clustering algorithm must be deterministic for fixed inputs/configuration. It should record thresholds and model configuration.

Proposed per-membership evidence score is a normalized combination of separate feature families, but weights are configurable and versioned:
- structural signal
- semantic signal
- evolution/co-change signal
- functional/test signal
- similarity/lineage signal

The report must expose the contributing evidence and score breakdown. Confidence must be calibrated against fixture outcomes or explicitly labeled uncalibrated; raw scores are not probabilities.

## 8. Topic labels and descriptions

Generate labels/descriptions from member evidence, but:
- label is a convenience, not evidence;
- store representative files/symbols;
- store the label-generation method and inputs;
- allow alternate labels;
- do not silently rename stable topic IDs on subsequent runs if lineage can be matched.

## 9. Cross-branch and dirty-worktree reconstruction

Model branch snapshots independently and create lineage relations:
- commit ancestor/descendant;
- branch contains symbol/version;
- branch diverged from base;
- dirty change overlays a branch snapshot;
- topic appears, evolves, splits, merges, or disappears across snapshots.

Working-tree changes must be represented as a separate overlay snapshot and not attributed to a commit that does not contain them. A single dirty branch can contain multiple topic clusters.

## 10. Output model

### Topic membership
`topic_id`, `member_type`, `member_id`, `relation`, `evidence_ids`, `direct_or_inferred`, `score_breakdown`, `confidence_label`, `alternatives`, `snapshot_id`.

### Topic node
`topic_id`, `label`, `summary`, `representative_members`, `memberships`, `branches`, `commits`, `tests`, `dependencies`, `lineage`, `risks`, `unknowns`, `topic_status`.

### Graph
Nodes include repository, snapshot, ref, commit, file, symbol, test, configuration, topic, capability, and evidence. Edges are typed and traceable. Graph schema version is explicit.

### Run report
`run_id`, schema_version, scanner versions, scope, snapshot fingerprint, coverage summary, completeness, topic proposals, alternative clusters, unresolved members, warnings, run status, output hashes.

## 11. Deterministic run stages

`CAPTURE → INVENTORY → PARSE → FEATURE_EXTRACTION → RELATION_GRAPH → TOPIC_PROPOSALS → EXPLANATIONS → EXPORT → VERIFY_OUTPUT`

Every stage:
- writes a stage manifest with input hashes/config/version;
- records start/end time and outcome;
- uses idempotent outputs;
- never mutates source clone;
- reports coverage and failures.

## 12. CLI contract (proposed)

`are reconstruct <repo-path> [<repo-path> ...] --output <run-dir> [--scope <path/glob>] [--config <file>]`

Optional future modes:
- `are reconstruct --resume <run-id>`
- `are inspect <run-id>`
- `are export <run-id> --format json|markdown`

CLI should return nonzero for fatal scan/run errors. Partial scans can produce a report, but completeness must be `PARTIAL` and downstream confidence/actionability limited.

## 13. UI contract

Run screen:
- repositories selected and scope;
- explicit snapshot/dirty state;
- one start button;
- stage progress, logs, warnings, scan coverage, and pause/stop at safe points.

Results:
- topic tree and graph;
- search/filter by branch, file, symbol, topic, evidence type;
- member panel showing why the item belongs to a topic;
- alternatives/overlap view;
- branch and implementation lineage;
- report export.

UI must not display topic assignments as certain when they are provisional.

## 14. Test and quality requirements

Unit tests for snapshot normalization, Git ref parsing, symbol extraction, date provenance, candidate feature scoring, overlapping membership, stable IDs, and report schema.

Integration fixtures:
- synthetic repositories with controlled histories and branches;
- dirty worktree containing independent topics;
- test-to-code mapping;
- duplicates and complementary versions;
- cross-repository interface;
- dynamic import/plugin registration;
- incomplete parser/scanner;
- malformed timestamps;
- symlink and submodule boundary cases.

Property/adversarial tests:
- source clone remains byte-for-byte and ref-for-ref unchanged;
- topic IDs and output stable for same normalized inputs/config;
- every membership has evidence;
- all score components are present or explicitly missing;
- no missing feature is treated as zero-confidence proof;
- unknown members remain in report;
- no path escapes repository/output boundaries.

## 15. Completion gate

MVP-1 is complete only when the CLI or API can execute a real run on at least two synthetic fixture repositories, produce the topic graph and report, pass all tests, verify source immutability, and provide reproducible run instructions. Architecture documents, stubs, or hand-authored example reports do not satisfy this gate.
