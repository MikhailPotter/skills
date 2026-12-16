---
name: review
description: Independently audit a brief, plan, study, design, code change, MR or PR, library or deliverable. Use for a standalone review, readiness assessment or re-review after feedback. Return a read-only report with evidence.
---

# Review

Answer the user's question about one identifiable version. Use their language for discussion, assignments and artifacts. Preserve literal identifiers and commands. An audit can start without a prior workflow, formal specification, Git history or execution record.

Keep the target, working tree, index, branches, cards, decisions and execution journal unchanged. Respect inspection-only requests. When runs are allowed, isolate builds and reproductions that could change files or data. Control external effects. Never publish comments, approve or merge a request, or perform irreversible actions as part of the audit.

## Resolve the question

Use the request and available project facts first. If plausible choices remain about the goal, object, version, comparison base or scope, show the concrete choices and wait for the user before dependent checks. For “review this library” with no clear purpose, ask what decision the audit should support, such as adoption, release, API usability or a specific failure. Clarify a complex decision one issue at a time. Leave separate exploratory work to the user's choice.

“Especially” prioritizes within the general review. “Only” bounds both work and verdict. Investigate causal paths as far as the question requires. Avoid unrelated searches. Give a separate short warning about an incidentally proven serious consequence outside scope unless excluded. Keep it out of the verdict.

Pin the complete object and relevant baseline for every participant. For changes, MRs, releases and other version-sensitive work use [target selection](references/targets.md). Derive expectations from applicable user decisions, versioned contracts, project rules and available primary sources. Check tests, consumers and history for context. Separate promises, actual behavior and assumptions. A test alone cannot establish intent. If sources conflict, show the practical difference and ask about unresolved intent. Mark unavailable evidence and continue unaffected checks.

## Coordinate the audit

Read [independence](references/independence.md) before sharing materials. Launch separate reviewer agents using the [reviewer briefs](references/reviewer-briefs.md). Apply the [review method](references/review-method.md) to checks, findings and reconciliation. Organize this work within the audit. If asked to evaluate an earlier review itself, include its judgments as the subject. That assessment cannot establish an independent verdict on the underlying work.

1. **Handle repeats first.** For a re-review, including “check the fixes”, give history to a separate reviewer. Check open, newly corrected and affected items first. Carry other dispositions forward with their grounds. Then run one fresh full review of the same snapshot. Include all changes since the agreed base. Only an explicit restriction such as “only R3” limits the repeat to that finding and related regressions. If history is unavailable, independently check what can be assessed now and leave unverifiable prior outcomes open.
2. **Choose independent questions.** Reassess risks even after prior approval. Match each material promise and risk to its required observation, reviewer, version and actual outcome. For full reviews apply every applicable separate role in the independence rules. For a narrow request assign the relevant independent checks within its limits. Explain inapplicability. Lack of access or an unavailable reviewer is a gap. Label any direct assessment by the coordinator separately.
3. **Run separate passes.** Use fresh contexts. Record required expectations before disclosure, then each independent assessment before revealing deferred evaluations. Reconcile the complete original. For large changes split by scenarios and contracts, account for every affected area and preserve the separate end-to-end pass. Identify generator rules and sampling limits where applicable.
4. **Complete the evidence.** Use the bounded confirmation procedure once across this snapshot. Record separate outcomes before grouping. Preserve preliminary evidence and continue meaningful checks even after finding a blocker. If a new material risk emerges within scope, add the required expertise and revisit affected conclusions. Replace failed, compromised or wrong-version checks at most once with a corrected method within those limits. Record residual gaps when no equivalent check can advance the conclusion.
5. **Reconcile.** Compare current independent results with prior items and relevant historical facts only after recording the fresh conclusions. Check the facts still apply. Resolve disagreements and assess consequences under the review method. Reconfirm snapshot identity before reporting.

## Report and stop

For readiness or compliance, choose the first applicable verdict within scope.

| Verdict | Condition |
|---|---|
| **CHANGES REQUIRED** | A blocking violation is confirmed or a demonstrated risk is unacceptable for the stated purpose. Show remaining gaps alongside it. |
| **INCONCLUSIVE** | No such obstacle is established, but required evidence, independent assessment, full-object reconciliation or resolution of a material dispute is missing. Identify the open claim and decisive check. |
| **PASSED** | Every required check in scope is complete and no obstacle remains. Retain nonblocking findings. |

Proven absence of a required artifact from the complete delivery is a violation. Inability to inspect the delivery leaves a gap. For a research question give a substantive answer with evidence and uncertainty without imposing a release verdict.

Lead with the answer, reviewed version, baseline and limits. Give blockers and material gaps first, then other supported findings by impact. Include evidence and observable recheck criteria. Omit implementation advice. Summarize each direction separately, including what was actually checked when nothing failed. Identify independent conclusions, disclosure order, reconciliation and its limits. On a repeat show prior IDs and outcomes separately. Use links to avoid repetition.

Return the report in the conversation. Save a separate copy only when requested or provided for by the project, outside the reviewed material and execution history. Identify any affected requirement, plan, task or delivered input precisely. An execution session needs explicit delivery of the report to act on it. The user decides whether to initiate further work. Stop at the report.
