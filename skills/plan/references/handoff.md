# Baseline, acceptance and revisions

## Keep three states distinct

| State | Where to describe it |
|---|---|
| Historical baseline | In the plan record each project and repository, full commit IDs or reproducible snapshot IDs, integration target, relevant local and generated files, configuration, toolchain and dependency versions. Provide an accessible snapshot or reproduction steps for material uncommitted inputs. Preserve user changes. |
| Expected task inputs | In each card specify the rule for selecting the base and artifacts, including the target for integration. A future result gets its actual ID in the journal once verified. |
| Actual state | In the journal tie the comparison to the worktree, commit or snapshot, local changes, available artifacts and provenance, relevant environment and target differences. Retain the versions compared, findings, rationale and actions. |

Check the current state before presenting the plan and again before recording acceptance. Require a fresh comparison at each task start and resumption, including integration and updates in the same run, after rebasing and before crediting results. Recheck changes between observation and assignment. Confirm a prepared worktree matches its assignment before the first edit.

Consider changes since planning as well as differences from the last confirmed state. Include expected predecessor work. The same commit can hide local or environmental differences. Trace impact on contracts, implementation, graph, checks, prior evidence and downstream consumers. Retain the original baseline. If comparison is impossible, identify the missing information and pause dependent work.

- If assumptions hold, explain why. Allow scoped local adaptation with renewed checks where needed. A different commit alone grants no permission to rewrite history.
- For a replaced input, assess the entire affected chain and preserve independent results. Under the same obligations and base selection rule, an original card keeps its revision. Execution records new inputs and a fresh attempt after reconciliation. Previously verified results needing revalidation use execution update cards in `tasks/updates/`. An unfinished update keeps its ID and advances its revision when material inputs change. Old reports cannot complete a new attempt.
- Changes to the base rule, architecture, decomposition or binding criteria require replanning. If the task is already solved another way, show the evidence and consequences. Changes to required behavior need a user-directed return to brainstorm. Account for all applicable consequences.

## Prepare a revision

When revising, inspect the current brief, previous package, relevant findings, execution history and actual work. Use a fresh plan revision such as `p2` and preserve earlier snapshots and reports. Keep task IDs for unchanged results. Issue fresh task IDs with predecessor links for splits, merges or replacements. Never repurpose retired IDs. Show changes to decisions, cards, dependencies and criteria. Identify affected outputs and justify any evidence carried forward. Repeat affected checks.

## Present and record

Use the [shared journal procedure](journal.md) for all changes. Identify the stable topic by evidence, never by recency or a similar name. All local worktrees and sessions must use the same authoritative record. For a transfer from a standalone chat, verify exact text and approval before registering a missing topic. On conflict reread the existing record. Never recreate an authorization from a local copy.

1. **Draft.** Name any unresolved material choice, coverage or review gap, missing proof of the approach or unclear acceptance condition. State what would resolve it. A defined future input can block assignment without blocking a complete plan.
2. **Ready for acceptance.** Confirm the active brief, baseline, complete coverage in scope, independent checks, consistent acyclic graph, usable cards, checks before assignment and overall acceptance. Close material objections. Freeze the exact relative paths and bytes of `brainstorm.md`, `plan.md` and every original `tasks/<ID>.md`. Keep the fingerprint, approval, live status, execution records and later updates outside the frozen package. Avoid placing a self-referential digest in the plan.
3. **Presentation.** Register the pending decision against the current generation before presenting the package for acceptance. If that fails, withhold presentation. For a replacement, suspend issue and acceptance under the previous revision even before first execution. Reconcile outstanding workers and reservations before completing a replacement. Draft discussion alone leaves the existing revision in force. Clear a pending replacement only on a confirmed decision and recheck authority.
4. **Accepted.** Verify the human decision names the unchanged, ready package unambiguously. Recheck the brief, baseline, exact contents and shared generation. Record the decision immediately with the exact snapshot and evidence of consent. Never edit the presented bytes to add approval. Conditional changes require a new revision. When replacing, invalidate old assignments, notify reachable workers and retain history. Wait for explicit execution scope even if earlier work was underway.

If registration fails, preserve the decision with its event identity and expected predecessor for retry. Report the synchronization gap, stop reachable affected work and reconcile pending actions with the shared record on recovery. Another session cannot rely on a decision confined to this chat. A conflict calls for reassessment without overwriting or duplicating a newer decision.
