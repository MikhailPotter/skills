# How to check a claim

Reviewers use the relevant sections through **Findings**. The coordinator also uses **Reconciliation**. Apply the [independence rules](independence.md) throughout.

## Requirements and effects

1. Trace each material promise to an observable result and a check that would detect its violation. Trace consumer-visible changes back to the decisions that justify them, including removed behavior, defaults and side effects. Investigate unexplained choices before calling them defects. Internal details need no separate product decision.
2. Check compliance with the plan and compliance with the current requirement separately. Find the first place the two diverge. A faithful implementation can expose a plan error. Check later authorized decisions, versions and exceptions before attributing one.
3. Follow the actual path beyond changed lines until the first observable consequence. Cross module, language, format and storage boundaries as needed. For shared state include other relevant readers, writers and event orders. Verify the dependency actually used, including local modifications. Say where the trace ended. A library contract violation alone says nothing about a particular application losing data.
4. When failure could resemble success, use a control from the same initial state. Change a decisive condition and observe the return value, persistent state and relevant external effects. Check recovery separately when it matters. For example, compare a timely empty response with a timeout on an empty cache. Continue the timeout case through a successful retry and check what the consumer reads under the actual freshness rules.

For changes, compare the same input under comparable conditions on the baseline and target. Match cause, symptoms, reachability and affected population. Report introduced, worsened, newly reachable or newly masked problems separately from unrelated existing failures. Identical test names or counts establish little. Preserve the actual outcome of any required check. If the baseline is unavailable, limit conclusions to what can be established on the target.

## Evidence

Before raising a material finding, test the strongest plausible explanation that would invalidate it. Check whether a supported input can reach the path, whether another signal distinguishes the outcomes, and whether the harness or environment caused the observation. Preserve actual failures and uncertainty. This challenge complements independent confirmation.

| Claim | Evidence to collect |
|---|---|
| Behavior failed | Exact result and inputs, applicable promise, environment, starting state and event order, command or steps, expected and actual observation at the consumer, independent repeat on that version |
| Obligations conflict | Both precise passages and an example where they cannot both hold |
| A written rule is broken | Applicable rule and version, scope, exceptions and exact violation |
| A design creates material risk | Verified premises, reachable scenario, mechanism, impact and remaining uncertainty. Distinguish exposure from an incident |
| Performance improved | Comparable baseline, target, workload, configuration, measurement method and variability adequate for the claim |

Send every claimed behavioral failure to the coordinator for [bounded confirmation](independence.md), even if discovered while checking another report. Written contradictions, rule violations and reasoned design risks stand on their own evidence. An unavailable runtime check leaves runtime behavior open.

For intermittent failures, preserve the original trace and verify the measurement. Prefer a reproducible event order. Otherwise specify conditions, stopping rule and interpretation **before** a series, then retain all outcomes. One successful attempt cannot refute a rare failure. Distinguish independently confirmed, refuted with evidence, observed but unconfirmed, and untestable cases. Never repeat an irreversible action for proof.

## Engineering quality

Check boundaries, simplicity, failure handling and the cost of a plausible next change. Trace what each layer hides, how far readers must travel to understand a value, who can change it and which related states or event orders must be held in mind. Identify synchronized edits and their concrete risk of drift. Keep future functionality outside the assignment.

For complex conditions, even in a single handler, identify invalid combinations, their owner, where transitions are enforced, and whether the data, state model or responsibility boundary can express the constraint directly. Check reachability and observable impact. Record the assessment and rationale even if the existing representation is adequate.

Consider all twelve prompts internally where applicable, including in projects without a style guide. Respect explicit project conventions and account for what tools already verify. Report only demonstrated consequences or concrete costs.

| Signal | Question |
|---|---|
| Mysterious Name | Do callers disagree about meaning or units? |
| Duplicated Code | Is this one rule, and how can copies diverge? |
| Feature Envy | Must a consumer enforce another component's private invariant? |
| Data Clumps | Can a real call mix fields from different groups? |
| Primitive Obsession | Can a wrong identifier or unit pass validation? |
| Repeated Switches | Which paths disagree about a supported case? |
| Shotgun Surgery | Does one rule require scattered manual edits in lockstep? |
| Divergent Change | Which independent changes interfere in this module? |
| Speculative Generality | Who needs this extension point and what does it already cost? |
| Message Chains | Does this expose internal structure or follow a stable fluent API? |
| Middle Man | Does forwarding preserve compatibility, isolate a dependency or protect a contract? |
| Refused Bequest | Which base-type guarantee fails for a substituting client? |

## Test evidence

Derive expectations independently of the implementation. For each changed test and material guarantee, name a realistic break that should fail and a behavior-preserving restructuring that should pass. Check that the right assertion fires for the right reason. Look for fixtures, mocks, earlier errors or compensating defects that let an incorrect result pass. A round trip through one converter can hide two matching errors. Use a known example or independent reader when the format matters.

Where risk and doubt warrant it, try a known bad revision or a single controlled fault in a disposable copy if allowed. Label this as a test-strength experiment. Check the original target separately. Distinguish evidence the result works now from protection against a future regression. Identify existing coverage, effective alternatives or the precise undetected risk.

## Findings

Keep stable IDs. Include version, location (entry point or symbol and available lines, or section and assertion), source of expectation, triggering conditions, observation or risk mechanism, consequence, reproducible evidence, limitations and the observable criterion for a successful recheck. Share common context once. Omit personal preferences, patches, implementation advice and lists of possible fixes from assignments, reports and summaries. The implementer chooses the remedy.

Assess each dimension separately.

- **Impact**. Critical threatens data or makes a core path unusable without a viable workaround. Important breaks a material guarantee or imposes a substantial demonstrated cost. Minor has bounded consequences. Identify affected consumers and recovery options.
- **Likelihood**. Give measured frequency with context, a justified qualitative estimate or “unknown”. Lab failures and reviewer counts do not estimate population frequency.
- **Evidence**. Separate observed facts, justified inferences and unresolved claims. Avoid invented confidence scores.
- **Blocking effect**. Identify the violated contract, mandatory rule, acceptance condition, confirmed regression or specific risk that makes the result unacceptable for its intended use. A minor mandatory format error can block. An optional improvement can remain visible after a pass. Track missing required evidence separately.

## Reconciliation

Keep every substantiated in-scope finding, even one raised by a single reviewer or one that does not block. First record the confirmation status of each behavioral report, including unresolved cases. Merge duplicates only when version, condition, promise and mechanism match, retaining IDs and evidence from all sources. Group distinct manifestations only around a demonstrated common cause. Preserve each trigger, consequence and recheck. A shared file or symptom is insufficient.

For conflicting conclusions compare versions, modes, criteria and inputs. Different cases may both be valid. Write down incompatible predictions and run the check that distinguishes them. Use a fresh independent reviewer with neutral facts from both sides within the remaining confirmation batches. Preserve uncertainty if it remains. A vote cannot settle it. Record new failures even after the last batch. Do not start a new chain.

Keep a short reason in the current review record for withdrawing a material suspicion, such as a refuting control, duplicate ID or inapplicable contract. Show withdrawn items when requested or material to the conclusion. Missing evidence alone cannot refute a claim.
