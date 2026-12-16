---
name: execute
description: Carry out or resume one task, selected tasks or an entire accepted software plan. Coordinate dependencies, implement or investigate, independently verify the delivered result and correct defects in scope.
---

# Execute

Deliver the assigned result on an identifiable version, with evidence of what the consumer gets. Use the user's language in conversation, assignments and written artifacts. Preserve project conventions and machine-readable identifiers.

## Establish authority

Find the accepted `brainstorm.md`, `plan.md`, original cards under `tasks/`, any applicable updates in `tasks/updates/` and the user's execution request. Acceptance and assignment can be in one message. Acceptance alone stops at recording that decision. Reuse an existing acceptance. If a required decision is missing or the named version is obsolete, report the exact discrepancy before proceeding. Never infer consent from files or silently substitute another revision.

For “continue”, recover the last unambiguous unfinished assignment in this conversation. Reconcile it with the shared record and the actual work. A recent entry from another chat cannot select the assignment. If necessary, show the competing scopes and ask which one to resume.

Read [journal operations](references/journal.md) and [dispatch](references/dispatch.md) before starting or resuming. Use the bundled [journal CLI](scripts/journal.py) against the same project journal across worktrees. Keep accepted files immutable. If the journal is unavailable, the active chain is uncertain or a replacement is pending, suspend affected assignments, work and acceptance until reconciled.

Check the **entire requested selection before dispatch**. Report blockers up front. If a missing prerequisite needs work outside scope, present the exact expanded and feasible reduced selections and wait for the user's choice. Dependencies already in scope run in their normal order.

## Run the assignment

- **One selected card** — the primary agent implements it personally and organizes independent checks.
- **Several selected cards** — the primary agent coordinates. Assign each card to a distinct implementer in a fresh context even when only one card is ready. Keep the agreed role through corrections. If a necessary assignment cannot be made, record the gap and advance other authorized work.

Repeat for each card, including updates and integration.

1. Reconcile the current plan, authority, base, guarantees, resources and actual environment. Obtain any mandatory observations **before** claiming the card. Bind one owner and attempt to the checked inputs. Confirm the working copy before the first edit.
2. Follow [implementation and author checks](references/implementation.md). Verify important architectural choices independently before dependent edits. Prepare the complete result relative to the agreed base.
3. Run the [acceptance and correction cycle](references/acceptance.md) internally. Apply [independence](references/independence.md), the [review method](references/review-method.md) and [reviewer briefs](references/reviewer-briefs.md). Start with full review. After corrections check relevant history first, then independently assess the cumulative changes and affected behavior. Expand to full review for broad or uncertain impact. Allow three automatic corrected submissions per logical task by default across all causes and attempts. Stop earlier on stagnation. Missing mandatory evidence prevents `VERIFIED`.
4. Reconcile again at acceptance. Release eligible successors within scope as soon as their own conditions hold. For a whole plan, demonstrate the combined result against the plan and brief, including independent review of the actual combined version.

At **any** step, including preflight, apply [input changes and challenges](references/input-changes.md) immediately if evidence undermines an input guarantee, an input changes or an update card is involved. Record even out-of-scope effects. Registration alone grants no permission to repair or execute additional cards.

## Stop at the agreed boundary

Resolve technical problems within scope. Report critical obstacles immediately with affected work, evidence, consequences and the condition for resuming. Continue independent work where authorized. Pause affected actions when the required outcome changes or a new product decision is needed (manual return to `brainstorm`), or when the accepted architecture, decomposition, base rule or acceptance obligations need revision under the same goal (manual return to `plan`). Preserve the evidence and exact versions. Wait for the user to initiate the return, accept revised inputs and authorize resumption.

Give the outcome for the selected scope, changes, verified versions, material limitations and links to results and evidence. For unfinished work include the checkpoint and next safe step. Distinguish card verification, combined readiness and the user's acceptance of the stage. Stop for the user. An independent audit via `review`, publication or deployment needs its own request.
