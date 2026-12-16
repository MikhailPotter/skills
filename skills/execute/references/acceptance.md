# Acceptance and correction cycle

The primary agent organizes verification for either scope. Use [independence](independence.md) to select separate agents and control disclosure, the [review method](review-method.md) for substantive checks and synthesis, and [reviewer briefs](reviewer-briefs.md) for assignments. Give reviewers these procedures and only the material appropriate to their phase. Keep the organizer's working history out of fresh contexts.

## Choose the pass before dispatch

Pin the exact submission, agreed base, inputs, environment and contract. Collect all applicable findings from one pass before requesting changes. Use [input changes](input-changes.md) on changed or disputed guarantees. Reconcile a moving target before continuing. Never transfer verdicts to a different snapshot.

**Full review** is required for the initial result, integration or combined acceptance, a disputed published output being replaced, explicit full-review requests, and when no complete earlier assessment exists. Also use it for changes to a contract, shared behavior with broad impact, a material new risk, invalidated assumptions, or an uncertain impact boundary. Assess the whole contribution against the agreed base. File count and patch length do not establish impact.

**Bounded correction** is available only after a complete review with traceable evidence for unaffected obligations. Compare the cumulative delta from that full pass and the latest edit. Map affected guarantees, callers, tests and dependencies. Include interactions, failure paths and nearby regressions. Independently recheck the key guarantee, all affected obligations and the boundary of the claimed isolation. For each unaffected area, record why the original observations still apply. If the boundary fails, extend this pass to full coverage on the same snapshot. Keep completed valid checks. No extra full pass is due just because a local fix succeeded.

## Check the candidate

1. **Check history first.** For corrections use a separate history checker. Cover open findings, changes since their observation, claimed fixes and affected prior decisions. Keep closed and rejected items with the grounds for leaving them closed. Reopen only on relevant new facts. Record outcomes and limits in `prior_check` as required by the [journal](journal.md), including after transfers or replacement of disputed results. If a known blocker demonstrably persists, return the failed batch without another discovery pass.
2. **Get current independent decisions.** Keep every mandatory role in [independence](independence.md), including tests, external consumers and end-to-end where applicable. Each fresh reviewer must reach a conclusion for this version. For material behavior, get expectations from the contract before showing code or proposed probes. Give the relevant scope without earlier conclusions or hints. After each initial judgment reconcile the full originals, verify any reused evidence, and resolve or record gaps. The history checker cannot supply a fresh role.
3. **Consolidate once.** Use the bounded confirmation procedure in the independence rules. Record consequences and preserve all evidence before any edits. A supported counterexample remains material even if found late or by one agent. Do not commission open-ended searches for more variants. Stop once the declared checks are complete or the remaining evidence gap is identified.

## Correct within scope

Block acceptance for established violations of requirements, mandatory rules or criteria, regressions, substantiated unacceptable risks, unresolved material disputes or missing required evidence. Preserve optional improvements without starting a correction. For a questionable input identify the applicable contract or evidence of regression. Keep extensions outside scope. If an unresolved scope choice determines acceptance, report it and pause the affected task.

Send one batch of blockers, consequences and recheck criteria without prescribing remedies. Correct by demonstrated cause. Require [author checks](implementation.md), including the original counterexamples and controls, on every candidate. A new manifestation of the same cause extends the regression set. A distinct cause gets its own ID. Neither restarts the budget.

## Stop automatic corrections

Default to three corrected submissions after initial discovery per logical task or combined result, unless the user specifies another finite budget. Count each correction once across causes, owners, branches, sessions, updates and attempts. Before editing record the next round and batch in the handoff. Reconcile `status.corrections`, disputes and linked history on resume. Include changes outside `revise`. Deduplicate events for the same round. A restart, fresh reviewer or transfer grants no extra rounds. If the count is unclear, reconcile before further changes.

Stop earlier if no safe informative check or new testable explanation remains. If the same cause survives two corrections, use one fresh diagnosis before any last attempt. For multiple cards transfer a stuck task only when needed under [dispatch](dispatch.md). For one card keep the primary implementer. Preserve the counter and evidence. No repeated diagnostic or handoff loop.

Review the last permitted submission normally. If it passes all gates, verify it. Otherwise stop automated edits and review for the affected work. Withhold `VERIFIED`, preserve the last version and report the remaining issue, evidence, rounds used and specific condition to resume. Use the applicable journal block for active work or challenge for a disputed published output. Do not start another batch on unresolved evidence alone. Continue independent authorized work. Resume exhausted work only on explicit renewed authority with a finite budget and a changed basis for progress.

## Verify and hand off

Immediately before `VERIFIED`, reconcile the active accepted bundle, authority, graph, owner, attempt, input chain, preflight evidence, actual final version and current independent coverage including the last full assessment and every subsequent delta. Require positive evidence for each mandatory criterion and completed independent checks. Verify substance yourself. The CLI guards transitions and evidence bindings. Check its result before releasing a successor. Reconcile again at final handoff.

Keep a linked record per attempt in project materials. Reference existing evidence instead of maintaining another status table.

- Identify the task and revision, base of its contribution, actual inputs, result locations and exact versions.
- For each criterion link the requirement, scenario, environment, commands, expected and actual observations, author results, independent assessments and disclosure record.
- Preserve finding IDs, confirmations, disputes, correction rounds, prior-item outcomes, material decisions, limits and remaining risks.
- When interrupted include the owner, copy, reservations, uncertain actions, completed work, missing input and next safe step for a fresh session.

Report only the readiness supported by this record. If integration was outside the assignment, distinguish verified components from an unverified combined result. Before combined checks, preserve the delivery_context from status for the grant. If combined acceptance was required, check the actual combination against all common criteria. Record the handoff with finish using the context checked, and investigate any mismatch. Reuse an integration review only when it covers that exact result and scope.
