# Independent passes

Use these rules for each independent check required by the current stage. A handoff between stages needs a separate instruction from the user. Embedded checks stay within the current stage. Use the user's language in messages and records.

## Coordinator

1. Pin the question, contract, version, base, relevant configuration and immutable evidence. Make an assignment map of claims, risk, role, snapshot, checks and any justified exclusions. Separate authors from judges. Give each independent role its own fresh context with no inherited conversation or access to other conclusions. If parallel capacity is limited, run isolated passes sequentially. A new prompt to the same context does not restore independence.
2. First separate the subject from opinions about it. Preserve binding choices, unresolved questions, constraints, source facts, test inputs, code and all relevant semantics. Temporarily withhold reviewer verdicts, sign-offs, earlier issues, author quality claims and hints about where a fix is. Check comments, search output, linked notes, titles and history too. Assessment markers in templates are hints only. Keep a map of withheld material. Never test a redacted build as the actual version.
3. Before showing proposed solutions, obtain the plan testability reviewer's own false-success scenarios from the accepted brief. For significant behavior obtain expectations from the contract before revealing implementation, tests or author reports. Engineering reviewers can inspect the change directly. Have each role commit its own basis, attempted falsification, observations, conclusion and limits in a message or isolated record.
4. Only then open the original in full to that reviewer. Compare withheld fragments, check that the assignment stayed intact, keep both the initial conclusion and any change with reasons. A newly discovered constraint needs its own assessment. Record role, version, exposure order and which claims retained independence. If disclosure order cannot be established or a cue leaks or cannot be separated, keep valid observations and identify the affected gap. Seek an equivalent blind check with a fresh agent. Repeating unavoidable disclosure does not resolve it.
5. For corrected execution results and repeat audits, a separate checker with history first verifies each old issue on that exact version, including controls and limits. After that record is fixed, commission an entirely fresh full pass at the same scope on the same version. Withhold the history and its check from the new team until their individual conclusions. A past approval has no weight. A user-requested narrow audit stays narrow and cannot discharge full acceptance.

## Full result review in execution and standalone audit

For the same scope use the same coverage on every full pass. These roles are additive. Account for each trigger and add coverage if new risks emerge.

- Code requires separate behavior and engineering reviewers. Both independently challenge the main guarantee.
- Changed tests, fixtures, mocks, harness or substantial behavior change require another reviewer of test validity, including expected results and realistic false positives.
- When a public contract, its delivery or compatibility is in scope, assign a separate external consumer reviewer covering the actual deliverable and promised compatibility.
- High cost of failure or doubtful key premise requires another independent attempt to break that premise.
- Add a specialist per material risk needing a distinct method, context or independent expert judgment, even on the same material. State what evidence they must obtain.
- For multiple related parts assign scenarios and contracts, plus a separate end-to-end pass without component verdicts.
- For non-code, separate independent questions by purpose and use different reviewers. Keep stage-specific checks. Only the user can narrow a standalone audit.

## Confirmation and stopping

In execution and standalone review preserve each observation including singleton findings. Before deduplication, for each alleged behavioral failure get a targeted repeat on the same version by a fresh agent distinct from its discoverer, author, coordinator and primary reviewers. Provide contract, setup and reproduction, not a demanded conclusion. Require an independent check of the expectation, actual result and control. One agent may check several other people's observations, returning separate outcomes. Direct documentary contradictions need a traceable proof. A newly discovered failure in any role needs another agent to confirm it. Reviewers return observations to the coordinator and never recursively delegate confirmations.

An intermittent failure survives one successful rerun. Record conditions, sampling unit, successes, failures, confounders and remaining uncertainty. Choose repeats to discriminate plausible causes and support the strength of the claim. Avoid significance claims from dependent or inadequate trials. Stop when resolved, blocked, or no safe informative test remains. Missing proof stays open. Do not count votes or infer correctness from silence.

If a mandatory role, independence or evidence remains missing, explain the exact claim and limits. Leave the brief or plan in draft, withhold VERIFIED in execution. A standalone readiness audit returns CHANGES REQUIRED for a proven blocker or unacceptable substantiated risk even when other gaps remain. Otherwise return INCONCLUSIVE for required gaps and PASSED only when required checks are complete. Preserve minor findings and residual limits separately.
