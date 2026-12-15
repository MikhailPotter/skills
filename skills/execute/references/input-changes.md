# Changes to inputs and their guarantees

Apply the [journal protocol](journal.md) even during preflight, review or a single-card assignment. Preserve all prior evidence and distinguish historical verification from current eligibility.

## Evidence against an unchanged input

1. **Register before continuing.** On credible evidence against a required property, suspend reliance on it immediately. This includes an explicitly supplied external audit after checking applicability to this version. Record the event ID, source (preflight, attempt or report), producer, artifact identity, guarantee, environment, observation and evidence. A guess or preference is insufficient. A missing proof alone blocks its own check.
2. **Confirm delivery.** Before assignment the input checker is responsible. During a single task the primary implementer records the event. In a coordinated assignment the organizer records it and the discoverer checks acknowledgement. If absent, the initiator retries with the same ID and content. Conflicting payloads require reconciliation. If disconnected, retain the exact event for recovery, stop affected work and notify reachable parties. Other sessions can rely on the event only once shared registration succeeds.
3. **Contain the effect.** Check that the challenge closes affected uses immediately across the graph, including derived outputs, integration and consumers through an update's logical target. Where independence is unclear, include all plausible uses. Record the blocked chain and resumption condition. Notify owners, pause at the first safe point, preserve copies and attempts, withhold acceptance and mark affected prior evidence stale. Check already incurred effects separately. Leave unrelated tasks running. Recheck before material external actions.
4. **Investigate the same input.** Test the observation, client and environment in isolation. Apply [independent confirmation](independence.md) to each claimed behavioral failure. Keep the objection open if unresolved, including intermittent failures. Link confirmation to the invalidated guarantee. Failure of a required property invalidates current verification of the producer as a whole. A separate unaffected use needs its own valid evidence and a dependency that permits partial reliance.
5. **Restore deliberately.** A refutation requires contrary evidence and an independent conclusion. Recheck every affected use, outstanding objection, environment, authority and input. Reestablish applicable guarantees before resuming. Never clear a separate objection by closing this one. An interrupted attempt with obsolete evidence needs a new attempt. Preserve the objection against the original artifact even if it is replaced and later reused.

Investigating the disputed input is allowed in isolation. Repair the source only when assigned, without requiring the failed guarantee as a prerequisite to its own repair. Verify the repaired result fully before dependent use. An unchanged input with a newly discovered defect calls for a challenge, without a fictitious replacement.

## A material input changed

First determine whether the accepted result actually changed. A moving branch tip alone proves little. If it did change, pause affected work, notify owners and [reconcile attempts](dispatch.md). Follow direct and indirect consumers to the end of each affected path. Preserve independently supported results. Document a finding of no impact with evidence.

The agent replacing the output must register the replacement and ensure the journal produces the necessary update cards under `tasks/updates/`. On recovery check for missing registrations and complete them without duplicating an event. Review generated content against the actual impact. A stale status alone leaves the work undefined.

| State at the change | Required handling |
|---|---|
| Original task T has never started | Refresh expected inputs in execution state. Keep T as the sole task. |
| T is underway or in review with unchanged obligations and base rule | Preserve the accepted T revision. Reconcile what can be reused and issue a new attempt on the new inputs. |
| A previously delivered result requires rechecking | Ensure one update U per separately checkable result, even if code changes seem unlikely. Combine multiple paths affecting that result. |
| A pending U now needs different inputs | Keep its ID, advance its revision and retain prior reasons and history. If underway or in review, reconcile and use a new attempt on reassignment. For blocked work first determine whether it started and whether the blocker persists. |
| A completed U needs another check after a new change | Keep its evidence and create a new U linked to it. Replaying the same event never creates another U. |

For a selected subset, register new cards and leave them for future assignment even when their targets were selected. A whole-plan assignment covers necessary updates within the approved plan. If the agreed approach or requirements must change, apply the manual return rules.

## Admit and verify an update

Check the card's target, trigger, old and new inputs, predecessor updates, scope, affected guarantees, exact checks and handoff. Ensure its own header identifies the actual producers, applicable external inputs, resources, base and preflight checks. Keep generated cards intact. Supply missing context in linked evidence and reconcile any discrepancy through the journal procedure before dispatch. Preserve all target obligations. Explain exclusions only for genuinely inapplicable conditions or the result the update itself must produce. Avoid self-dependencies and recheck the graph for cycles.

Repeat applicable preflight observations in the update's own environment. Run the normal implementation and acceptance cycle even if the contribution is unchanged. Record the checked result and its original contribution base separately from the input used for compatibility.

At `VERIFIED`, ensure the journal associates the logical target's output with this update's actual attempt, inputs, version, package when present, guarantees and evidence against the current output generation. Then recheck affected successors. For example, after U001 revalidates T2's client against a replacement package, a new T3 requiring the current T2 client must use that U001 attempt and matching package. A previously completed integration may need its own U depending on U001. Never silently replace a version explicitly pinned by the card.
