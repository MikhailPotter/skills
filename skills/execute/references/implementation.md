# Implementation and author checks

## Before dependent edits

Trace a consumer action through the affected code, data and dependencies to its observable outcome. Inspect nearby precedents, vocabulary, tests, project rules and reasons for relevant earlier choices. Recheck assumptions from planning against the actual project. Distinguish mandatory decisions from local details left open. A repeated defect in existing code does not establish a convention.

Confirm that each consequential architectural choice received an applicable independent review before implementing code that relies on it. Reuse an applicable plan review. For a new consequential choice left within scope, give a separate reviewer in a clean context the proposal, source facts and constraints under the [disclosure rules](independence.md). Adapt this brief.

> Evaluate [proposed mechanism] against [consumer guarantee, constraints and evidence]. Test the decisive assumption. Compare the work imposed on consumers with the simplest viable approach. Who owns state and errors? Trace one plausible next change and identify synchronized edits, risks of divergence and costs of reversal. Return evidence, consequences, open questions and a criterion for rechecking any material objection. Leave the implementation choice to the author.

Resolve material objections and recheck a materially revised choice before dependent work. If the agreed architecture must change, stop there for a return to planning.

Before adding a dependency, verify the plan's assessment still covers the **exact version and target conditions**, even if the user specified it. Fill material gaps using applicable primary sources and isolated checks. Establish the benefit over existing facilities, maturity, platform and distribution constraints, relevant known risks and transitive dependencies, maintenance, integration, upgrade and replacement costs. Distinguish documented guarantees from observations. Probe undocumented behavior on meaningful inputs and justify remaining exposure. An unproven mandatory assumption blocks adoption. Never substitute another mandated package or version on your own.

## Build one solution

For a defect, derive the violated rule and its boundary from the contract and caller behavior. Before editing, choose a finite regression set with the original failing input, representative meaning-preserving variants, and a control where the outcome must differ. For example, a reader preserving repeated values should preserve both adjacent and separated duplicates in order, while distinct items must stay distinct. Check the real consumer. Fix the demonstrated cause. Keep each counterexample without enumerating every possible spelling or silently expanding the contract.

Check whether an existing mechanism or deletion suffices. Separate necessary preparatory refactoring and preserve behavior. Keep the change within the card. Use focused checks as each scenario starts working. Simplify locally and rerun. After related scenarios, review the whole structure. Share an abstraction only when there is a common rule and a demonstrated benefit. Similar code may implement different obligations.

For complex conditional logic, even a single handler, record allowed outcomes, a forbidden combination and the transition that might create it. Identify the owner and compare actual enforcement with excluding the combination through the state or data model or ownership boundary. Check reachability, including failure, cancellation and retry where applicable. Explain the tradeoff, remaining runtime checks and evidence for the actual representation, including a decision to retain it.

| Work | Evidence to obtain |
|---|---|
| Defect or new behavior | Derive the expectation independently. When reliable testing is available, take one example at a time. Observe failure for the intended reason, implement it and observe success. A broken fixture cannot establish the defect. |
| Refactor, optimization or migration | Capture the baseline first. Demonstrate promised equivalence, comparable workload measurements and variation, or record preservation through the required transition including interruption and recovery where applicable. Respect the agreed compatibility window. |
| Library or SDK | Build or obtain the exact deliverable. Use a clean external client, verify the loaded package, exports, types, ordinary and error paths and promised compatibility. Separate local build evidence from claims about publication. |
| Investigation | Record question, distinguishing predictions, inputs and method, stopping conditions, actual observations and limits. An inconclusive but valid report unlocks only work whose required evidence it supplies. |

For **every new or changed test**, identify a contract violation it should catch and a behavior-preserving restructuring it should survive. Avoid deriving expected values from the same implementation. For example, a round trip through two matching mistakes can pass. Compare encoded bytes with an independent fixture or client. For material doubt, exercise the test against a known defective version or a single controlled fault in isolation. Keep deliberate faults out of the working result. If a normal test is unsuitable, explain why and obtain equivalent consumer evidence or record the gap.

## Integration only when assigned

The assigned integration implementer checks the target, actual contents and contribution boundaries. For example, if B already includes A, incorporate the necessary chain only once. If the target already contains an equivalent of A, establish equivalence and account for only the missing contribution. After rebase or a base change, compare both content and behavior, even after a conflict-free operation. Recheck need, compatibility and duplication. Pause if the composition is unclear. Record local adaptations and repeat affected checks and combined acceptance on the exact final result.

## Prepare a reviewable version

1. Reread the entire contribution against the agreed base, including new files, relevant uncommitted changes and generated outputs. Check omissions, unintended behavior, errors, readability, structure, compatibility and tests. Fix evident problems, repeat affected checks and inspect the resulting changes.
2. On the submitted version run mandatory project and card checks, applicable type, build, style and behavior checks, the affected component's suite and its consumer checks. Run the full project suite for changes to shared mechanisms, unclear impact, project requirements or final integration. Reuse identical runs only for unchanged versions and conditions.
3. If a failure may predate the change, reproduce it on the agreed base under comparable conditions. Compare causes, symptoms, reachability and extent. Treat newly exposed or worsened failures and masking of new errors as relevant. Keep unrelated defects separate. A failed mandatory check still blocks acceptance. Preserve uncertain or intermittent outcomes.
4. Save the exact base, contribution, full result, input and artifact identities, conditions, commands, actual observations, criterion coverage and gaps. Resolve remediable failures before submitting. If a resource is unavailable, still complete meaningful independent checks. Preserve the presented snapshot throughout [acceptance](acceptance.md).
