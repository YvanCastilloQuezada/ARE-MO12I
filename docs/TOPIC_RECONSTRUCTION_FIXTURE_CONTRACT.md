# ARE MVP-1 — Topic Reconstruction Fixture Contract

**Status:** Test contract / implementation not yet present  
**Architecture reference:** `ARE_AUTONOMOUS_OPTIMIZATION_ARCHITECTURE.md`

This contract validates Topic Intelligence before any optimization or mutation is permitted.

## Fixture scenarios

### F01 — Clean single-topic branch
Given a repository with one branch, a coherent topic, commits, and tests, ARE should produce one dominant topic with explainable membership.

### F02 — Mixed-topic branch
Given a branch with changes to several unrelated capabilities and no topic-specific commits, ARE should reconstruct multiple candidate topics from symbols, code semantics, tests, dependencies, and diffs. It must not label the branch as a single topic.

### F03 — Uncommitted mixed work
Given a dirty clone with staged, unstaged, and untracked files, ARE must capture the working-tree snapshot and distinguish it from committed refs. It must not overwrite or clean the tree.

### F04 — Parallel branches with related topic
Given two branches implementing parts or variants of the same capability, ARE should identify a shared topic lineage, preserve branch-specific variants, and show merge/consolidation candidates without assuming they are equivalent.

### F05 — Duplicate implementation
Given exact or near-duplicate functions, ARE should identify similarity evidence and distinguish duplicate candidates from legitimate variants. Similarity alone cannot authorize replacement.

### F06 — Older superior implementation
Given an older implementation with stronger tests or broader validated behavior than the newer implementation, ARE must not select the newest implementation solely by timestamp. It should compare evidence and explain the preferred candidate or mark REVIEW.

### F07 — Dynamic and indirect references
Given plugin registration, reflection, dynamic imports, runtime-loaded modules, configuration references, public exports, generated code, migrations, or unresolved runtime routes, ARE must preserve uncertainty and block confident removal.

### F08 — Ambiguous topic clustering
Given files or symbols that could belong to multiple topics, ARE must retain overlap, alternatives, and confidence. It must not force a single-parent classification.

### F09 — Unknown date provenance
Given file timestamps that do not establish creation time and Git history with incomplete rename/copy evidence, ARE must label creation chronology UNKNOWN or INFERRED and preserve source provenance.

### F10 — Cross-repository topic
Given two selected repositories with an interface, API, or shared capability relationship, ARE should propose a cross-repository topic graph while maintaining separate repository identities and scope boundaries.

## Required output fields per topic membership

- topic_id
- member identifier (file/symbol/commit/test/config)
- relation type
- evidence references
- direct/inferred classification
- confidence score and confidence explanation
- alternative topic membership (if any)
- source snapshot identity

## Determinism and repeatability

For the same snapshot, scanner versions, configuration, and deterministic seed (if applicable), topic output should be stable. If any nondeterministic model component is used, ARE must record model/version/config and separate semantic suggestions from deterministic evidence.

## Required assertions

- Branch name alone does not define topic.
- Commit boundaries alone do not define topic.
- No commit is not equivalent to no development history.
- File name/path is not sufficient classification evidence.
- Similarity does not equal functional equivalence.
- Newest is not automatically best.
- Missing reference does not prove dead code.
- Unknown is preserved as unknown.
- Topic membership is explainable and auditable.
- The original clone remains unchanged in reconstruction-only mode.

## MVP-1 completion evidence

A test run must demonstrate all fixture scenarios, produce machine-readable topic membership, explain every candidate cluster, preserve uncertainty, and verify no filesystem mutation. A report without fixture execution is not PASS.
