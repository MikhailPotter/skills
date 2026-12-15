# Task cards and the graph

## Find useful boundaries

Start with one result a consumer can verify. Split where a separate result gives earlier feedback, unlocks work, reduces transition risk or allows safe parallel work. Keep all layers and checks needed to prove that result together. Try merging neighbors that rely on the same unfinished check and splitting the hardest task at an earlier testable result. Weigh preparation, handoff, integration and inconsistency costs. Explain the boundaries you keep.

Test each card as if another person opened it later with only the project and its links. They must be able to find the accepted brief and decisions, obtain inputs, identify permitted changes, verify the result without future tasks and hand it off without the author's help. Check existing links. For future results name the producer, retrieval path and proof required.

## Fill in the YAML

Start from [the task template](../assets/task.md). Keep exactly its fields, including empty collections. Use plain YAML without anchors, aliases or tags. Use identifiers matching `[A-Za-z][A-Za-z0-9_-]{0,63}`. Quote strings that YAML could interpret as numbers, dates or booleans. The example below illustrates a dependent card.

```yaml
id: T2
plan: p1
revision: 1
kind: task
outputs: [verified_commit, verified_client]
depends_on:
  T1: [verified_commit, verified_package]
branch_from: T1
external_inputs:
  - id: previous_package
    source: release_archive
    version: "1.0"
    evidence: package_identity_and_access
preflight_checks:
  - id: read_duplicates
    input: T1.verified_package
    applies_to: consumer_environment
    evidence: installed_api_result
resources:
  - id: shared-test-store
    access: exclusive
    phase: verification
```

- Match the filename to the card ID. Keep IDs distinct even ignoring case. Reserve `U` followed by digits for execution updates. Use the same plan revision across cards and a positive integer card revision. Choose `task`, `research` or `integration`.
- Give `outputs` one or more distinct names. Give independently usable guarantees their own names so a dispute can be traced to the right consumers. Define each output in prose with its acceptance evidence. Include `verified_commit` when providing a verified Git base. In `depends_on`, map each required predecessor to the nonempty list of its declared outputs needed here. Use `{}` without predecessors.
- Set `branch_from` to a predecessor whose `verified_commit` is required. Otherwise use `null` and spell out the starting rule, such as a confirmed target tip or pinned snapshot. Without Git give the snapshot source, version, contents and verifiable digest. Omit requirements for nonexistent commits or packages.
- For each mandatory external input give a unique ID, source, version rule and proof of access and identity. In prose specify the exact location and how to verify it in the intended environment. A task charged with obtaining a result cannot require that same result to start.
- Use `[]` for absent external inputs, extra probes or shared resources. Write requirements in the card. Record actual attempts, observations, versions and status in the shared journal.

## Check each dependency

For a live dependency on a revocable project result, keep both tasks in one topic with an explicit edge. A free-text external source cannot carry another topic’s withdrawal. When this is impossible, identify the unresolved prerequisite before presenting the plan.

Describe the contract property used, source requirement, compatibility rule, actual artifact and evidence needed. Distinguish a verified result, a commit suitable for branching and presence in a particular integrated version. Use the current verified producer for the logical output, including an applicable update and its actual attempt. Preserve explicit version pins. Require evidence that related inputs came from compatible versions.

Trace what would lose its basis if that property were disputed on the *same* artifact. Include indirect consumers and already integrated results. Without evidence of independence, treat plausible related uses as affected. Identify genuinely independent uses and their separate evidence. A missing proof leaves work waiting. A credible contradiction calls for recording the issue and suspending reliance on affected evidence under the [journal rules](journal.md), even before assignment. Avoid inventing a replacement event or authorizing unrelated fixes.

At significant risk reproduce the available path in isolation with only declared inputs. Exclude hidden caches, local packages, run order and settings. For a distributed library check installation and public import where relevant. Identify what was actually reproduced and what must wait.

## Describe preflight checks

List **every** extra observation required before assignment in `preflight_checks`. Give each a unique stable ID, an input declared as `T1.output` or a bare external ID, the required environment and evidence type. Reconcile each entry with the operation, reference outcome, failure signal and proof in the text. An empty list still requires authority, current versions, provenance, availability, resource and base checks. Put checks that require this task's own output in acceptance.

For example, for `read_duplicates` require installation of the exact T1 package built from the given commit into T2's isolated environment. Verify the loaded module's origin. If the contract preserves duplicates, call its public reader with two adjacent identical records and retain the actual list. A producer's report alone cannot prove this consumer observation.

Require positive evidence tied to the exact package of documents and card revision, check ID, producer and attempt, actual inputs and their validity, consumer environment and significant configuration. Specify what to retain, including method, observer, time, actual result and accessible evidence. Recheck the binding at assignment, resumption and verification. A change requires reassessment and fresh evidence where needed. A probe grants no assignment.

## Plan concurrency and integration

Keep preferred order, overlapping writes and resource contention separate from result dependencies. Isolate parallel edits in separate branches and worktrees. Isolate ports, test data, simulators and namespaces where possible. Otherwise declare each shared resource once per phase with a stable common ID, exclusive access and the phase ID, including preflight when applicable. Require workers to acquire the phase's set together, wait on contention, release after use and check ownership and occupancy after interruption. Allocate persistent unique values such as migration numbers in disjoint ranges or by a single allocator. Check combined application.

If a verified predecessor commit suffices, allow branching from it before merge. For independent source branches needing one base, add an integration card first. Verified artifacts or a base already containing every contribution may suffice. Give each required merge result its own integration card. State the target, inputs, integrator's authority, permissible local adaptations and combined checks. Check what is already present, include each contribution once and establish equivalence after history changes. Recheck interactions, continued need and joint acceptance on the actual resulting version even after a conflict-free rebase. Require a verified combined version and report. Publication needs explicit authority.

## Verify coverage

For each meaningful card and overall criterion give initial conditions, action, required observation, preserved behavior, plausible failure and reproducible evidence. Derive expectations from an accepted requirement, independent example or verified baseline. Use real commands where known and describe a future consumer action when a command does not yet exist. Assign combined checks to a specific card. Identify what partial success cannot establish. Allow additional in-scope review scenarios.

Check the graph against the cards with the [journal tooling](journal.md). Resolve missing nodes, unknown outputs, cycles and inconsistent revisions or checks. Confirm a possible first step or precise external obstacle. Even a root node waits for all its mandatory inputs. Separately compare the actual wording, risks and expected observations against the graph. Structural validation alone cannot settle them.
