# Dispatch and resume

Use the [journal](journal.md) for all transitions. A readiness summary describes a point in time. Reread after a conflict. Require a successful response for the intended operation and identity before acting on it. If the outcome is uncertain, reconcile before retrying.

## Check the whole assignment

1. Match the stable topic ID, current generation, user decisions, exact relative paths and contents of the accepted bundle and the assigned scope. Bind first execution through the existing common topic record. Check each update's own revision and contents separately. Resolve pending decisions, missed events and conflicting records before relying on old evidence.
2. Cross-check the plan against card headers and prose. Trace direct and transitive prerequisites. Check for missing nodes, cycles, impossible base choices, conflicting requirements and mandatory observations omitted from `preflight_checks`. Treat an unresolved discrepancy as a blocker. An additional acceptance probe within existing requirements is allowed.
3. Inventory each prerequisite, external input (including those of root tasks), owner, work area, resource and access constraint. Distinguish inputs produced later within the assignment from missing prerequisites outside it. List all known problems per affected card, including deferred checks that can run only after an input arrives.

For example, the user requests T2 and T4. T2 requires an unavailable commit and package from T1, then a local compatibility check. T4 is ready. Offer **T1, T2, T4** (start T1 and T4 first) or **T4 only** (defer T2). Wait before either launch. If no subset can run, say so. Identify any external blocker neither choice would remove. Once scope is settled, schedule without asking about each dependency.

## Admit each attempt

Repeat these checks at assignment, resumption, after a base change and before verification. At handoff recheck that the evidence still applies.

- **Compare three states.** Preserve the planning baseline. Resolve the card's base rule and required inputs. Inspect the actual copy, full commit IDs, target branch, local edits, new and generated files, artifacts, configuration, tools and dependencies relevant to the choice. Without Git, use an accessible reproducible snapshot with a content identifier. Capture material uncommitted inputs. Preserve unrelated user edits.
- **Explain differences.** Review changes since planning and since the last confirmed state, including expected predecessor contributions. Even an identical commit may have different local inputs. Record versions, effects on decisions, implementation, checks and downstream consumers, grounds to proceed and any adaptation. If comparison is impossible, identify the missing evidence and pause.
- **Resolve every input.** Match each required property to a current guarantee, actual producer and attempt, result identity, version or compatibility rule, provenance, environment and accessible evidence. Check the content loaded by this consumer. A cached namesake proves nothing. Distinguish a verified commit (possibly before merge), a matching package, presence in an integrated target and an external resource. Require all listed conditions together. For an update or a disputed guarantee see [input changes](input-changes.md).
- **Observe before assigning.** Run each required preflight in authorized isolation in the specified environment with the actual configuration. Record the check ID, operator and time, method, expected and actual observation, outcome and accessible evidence. Bind these to the bundle, card revision, all input identities and validity generations, producer attempts and environment. For example, load the installed package outside the source tree, verify the import origin and actually call the API with duplicate records. The producer's report cannot establish that local result. Even an empty check list still requires the other checks.
- **Claim once.** Have the journal atomically recheck authority, revisions, availability, conflicts, inputs and required evidence and bind them to one owner and attempt. A preflight grants no edit rights. On rejection reconcile all causes. Verify the prepared worktree matches the claimed inputs and observed environment before edits. Suspend on drift, refresh observations and reissue after a material input change.

For a Git checkout, useful starting observations are `git rev-parse HEAD`, `git status --short --untracked-files=all` and `git diff "$base" --` with the resolved contribution base. Inspect untracked content and relevant ignored inputs separately. A commit diff cannot account for local package substitutions or generated configuration. Capture the actual identities before and after the work so unrelated local changes stay distinguishable.

## Schedule work and resources

Recompute readiness on acceptance, resource release and input change. Use available capacity immediately. If T1 unlocks T3, T3 need not wait for an independent T2. Follow explicit priorities, then favor reducing material uncertainty or opening other work.

Use separate branches and worktrees for parallel edits. Sequential work can use a suitable isolated copy. Read-only research needs no branch. Isolate shared data, simulators, ports and namespaces. Otherwise reserve all resources needed for a conflicting phase together, including during preflight and review. Wait if unavailable and release after actual use. For persistent identifiers such as migration numbers, allocate distinct ranges or serialize allocation and verify uniqueness when combined.

## Worker brief

Send a fresh implementer the filled brief and [author procedure](implementation.md). Omit unrelated conversation and unverified theories. Give access to primary sources.

> Implement [card and revision] for [user's request and limits] as [owner, attempt]. Work in [copy, branch, allowed files and resource phases]. Read [brief, plan, decisions, card, project rules]. Confirm [base, input identities, evidence and environment] before editing. Resume from [prior snapshot, known actions and open findings if applicable]. Deliver [consumer result and guarantees]. Run [mandatory checks] and relevant additional probes. Send the organizer material design questions before dependent edits, immediately report challenged inputs or drift, and confirm any required journal event was recorded. Return the complete version, contribution base, artifacts, checks and observations per criterion, gaps and next safe action. Preserve the submitted version for independent review. The organizer coordinates verification and other cards.

## Recover or transfer

Locate the prior copy and owner. Confirm whether the worker stopped and what happened to outstanding operations, launches, external effects and reservations. Inspect actual work, inputs, proof and pending reports. A timeout does not free ownership. Reconcile before releasing a resource or retrying any action. Never repeat an irreversible operation for evidence.

Resume an applicable attempt only after the journal agrees. On transfer, confirm the prior owner stopped, preserve their checkpoint and assign a new attempt. A change of owner alone preserves the card revision. Keep late reports as history. They cannot close a different attempt.
