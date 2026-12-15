# Technical decisions

Scale the work to the consequences of being wrong. A small edit can change a public guarantee, who owns state, how components interact, data integrity, operating cost or the cost of reversing a decision.

## Find the deciding evidence

Before designing a nontrivial mechanism check the project, standard library, platform, existing dependencies and available implementations. Test whether repeating a local pattern would reproduce the problem.

For complex or unfamiliar work, research external precedents whenever they could change the choice. Start with the question that would change the recommendation. Use applicable primary sources such as versioned documentation, source, decision discussions and confirmed incidents. Look for failure modes, migration costs and reasons others abandoned a mechanism. Identify which conditions transfer. Stop when further evidence is unlikely to change the decision.

For a decisive unknown seek direct evidence first. If necessary and authorized, run the smallest isolated, reproducible probe. Record the question, versions, inputs, different predictions, observation and limits. Keep experiments separate from product changes and distinguish observations from planned checks.

| What remains open | Planning outcome |
|---|---|
| A known input arrives later | Define its source and proof of fitness. The card waits for it. |
| A local implementation detail | Leave it to the worker within the stated guarantees. |
| A necessary check is missing | Identify the gap. Keep the affected proposal in draft. |
| Feasibility still needs substantial investigation after checking sources and feasible probes | Submit a research plan alone. State the question, available method, limits, outcomes that support or rule out each approach, stopping rule and reproducible evidence to return even if inconclusive. List deferred implementation requirements and what would allow replanning. |

Research can be accepted while its question remains open. Its execution provides evidence for a new user-requested planning pass. Completion alone establishes neither feasibility nor permission to implement.

## Compare consequential choices

1. Apply the [independence procedure](independence.md). Prepare a short sketch in parallel with a separate author working from the same brief, project facts, constraints and comparison criteria. Add a third author if the risk or range of mechanisms warrants it. Withhold preferences and other sketches. Ask each for a mechanism, consumer example, responsibilities, largest risk and a way to disprove the key assumption. If only one option is viable, explain why.
2. Compare the direct solution using existing capabilities. Show what extra machinery prevents or saves and what maintenance it adds. Merge duplicate proposals, test the decisive difference and check that any combined parts work together. Agreement between authors is insufficient evidence.
3. Exclude options that violate accepted constraints. Compare remaining options on the same significant scenarios. Weigh applicable differences in correctness, consumer effort, coupling, testability, reliability, performance, migration and operation. Cite measurements for quantitative claims. Prefer simplicity and reversibility for comparable benefit. Avoid arbitrary scores.
4. Have a separate reviewer who authored none of the sketches challenge the choice, simpler alternatives and assumptions in a fresh context. Recheck material changes. A missing required independent assessment leaves a draft.

For each significant choice record in the plan the binding decision, alternatives, decisive evidence with versions, trade-offs, residual risk and what would reopen it. Distinguish user requirements, binding design choices and discretionary details. Choose one implementation.

## Test boundaries and changes

- Show ordinary use, a consequential failure, retry or cancellation, who owns state and where the rule applies. Mentally remove each substantial new or affected abstraction. Trace where its data, rules and checks would move. Compare client mistakes and the coordinated edits needed for a plausible next change. Keep that hypothetical feature outside scope.
- **Complex conditions require a model check even in one existing handler.** Ground the constraint in a requirement or project rule. Identify permitted outcomes, a forbidden combination and the transition that could produce it. Compare the current representation with making the invalid state impossible through state, data or ownership. Weigh compatibility, migration cost and remaining runtime checks. Record the rationale even if keeping the existing model, then carry a distinguishing consumer scenario into the card.
- For example, if delivery after confirmed cancellation is forbidden, queue a response, confirm cancellation, drain the queue and observe no delivery. Without cancellation expect one delivery if that is the contract. Waiting briefly without showing that the queue drained could miss a delayed callback.
- Separate format support, preservation of old data and coexistence of versions. Honor explicit retirements. A one-time conversion may need completeness checks, interruption handling and recovery without ongoing support for old formats. Ending support alone grants no permission to delete data.
- For accompanying refactors identify the concrete cause or requirement, why less change is insufficient, the cost across components and dependencies, transition risks and checks for preserved behavior. Drop dispensable work.

## Assess every new dependency

Evaluate the exact version in target conditions even when mandated. Record evidence for each applicable area.

| Area | Questions to settle |
|---|---|
| Need and quality | Which scenarios benefit? How mature are the mechanism and API? Which limitations remain? |
| Fit | Which environments and versions must work? Are use and redistribution compatible with project constraints? |
| Security and maintenance | Which known risks affect this use and version, including transitive dependencies? What support and fixes exist? Lack of evidence cannot establish safety. |
| Total cost | Compare integration, adaptation, updates, replacement and consumer costs with maintaining a local solution. Justify exposing native types or adapting them in terms of client obligations, errors and compatibility. |

Separate public guarantees, version-specific observations and assumptions. For undocumented behavior, reproduce significant cases, assess the cost of failure, safeguards and acceptable residual risk. Check what versions consumers can actually install. An author's lockfile may leave clients unconstrained. Specify version limits or repeatable checks as justified. Require a version and applicability recheck before addition.

Do not silently replace a prescribed package. If incompatibility changes a user constraint, explain the evidence and await a return to brainstorm. Reassess affected conclusions when risk, support, environment, requirements or a planned upgrade changes. A newer release alone does not require migration.
