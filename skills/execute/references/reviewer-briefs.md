# Reviewer assignments

The coordinator selects separate reviewers under [Independence](independence.md). Adapt the common instruction and only the relevant prompt to the user's language. Supply the actual question, scope, restrictions and permitted evidence for the current phase. Keep other assignments, expected verdicts, prior reviews and suggested remedies out of fresh contexts. Give the primary code reviewers the same key promise without hints about a suspected defect.

## Common instruction

> Independently check the assigned question. Respect the stated scope, access and execution limits. Use only material released for this phase. Request missing facts from the coordinator. Keep the target and project state unchanged. Isolate permitted probes and control external effects. Follow the relevant [review method](review-method.md). Return evidence directly to the coordinator. Do not delegate or repair anything.

> Before seeing others' evaluations, record what you saw, the criterion and version, what you checked, observations, conclusion and limits. Include the basis for positive conclusions and the findings with recheck criteria. Flag consequential observations promptly as provisional. Report any early exposure to evaluations and which question it affects.

## First phase for significant behavior or plan testability

Give only the goal, scope, compatibility commitments, constraints, original decisions and relevant primary requirements. Include a neutral snapshot identifier if needed. Withhold implementation, file list, tests, author reports and hints. For plan testability also withhold the plan, cards and proposed checks. Wait for recorded expectations before releasing the next phase.

> From these requirements derive the observable outcomes and plausible false successes. Identify inputs or event orders and observations that distinguish them. Record the expectations and uncertainties now. Stop here until the coordinator supplies the material to check.

## Independent examination

Release the exact target and baseline as applicable, consumer entry point, rules, execution conditions, allowed commands, factual observations and gaps. Include relevant new and uncommitted material. Keep separable evaluations deferred. Engineering and other roles without a preliminary phase can start here. Give the reviewer the applicable prompt.

| Assignment | Prompt |
|---|---|
| Behavior | Reconcile your recorded expectations with all applicable conditions. Test the promise from the consumer's perspective. Seek a counterexample. Trace missing, extra and misunderstood behavior in both directions. State how each significant expectation fared. |
| Engineering | Independently try to disprove the same promise through reachable code and state transitions. Apply the engineering and test evidence sections of the method. Check rules, error paths, domain constraints, responsibility boundaries and cost of change. |
| Tests | Determine the source of each expectation, which defects the checks actually detect and which acceptable changes they tolerate. Apply the test evidence section, including isolated experiments where appropriate. Account for relevant unchanged tests. |
| External consumer | Exercise the public contract from a clean client. Verify what was actually installed, loaded and observed. Apply the package checks below. |
| Counterexample | Challenge the central promise under its stated conditions by an independent route. Return inputs, event order, expected and actual effects or the conditions explored without finding a violation. |
| End to end | Follow the entire critical path independently before reading component assessments. Compare what each producer emits with what consumers actually read through the transitions that matter. |
| Specialist | Check the specified material risk with the required method and evidence. Identify applicability and residual uncertainty. |

For a specialist, specify the distinguishing observation, for example values preserved across interrupted migration and restart, late responses after cancellation, measured latency on a representative workload, or task completion through the required interface. Choose by risk and method.

### Package checks

Use the exact distributed artifact when that is the claim. To evaluate a candidate, build by its supported packaging process if needed. Install into a clean project without repository imports, workspace links or accidental fallback to another installed version. Verify artifact identity, resolved paths, exports, types, build, representative use and errors in the promised environments. Separate source inspection, local builds and actual delivery.

For promised compatibility, compare against the relevant baseline with an existing consumer. Source compatibility calls for an unchanged client source. Binary compatibility calls for the existing compiled client without rebuilding it. Check older persisted formats or documented migration when relevant. For retired support verify the promised transition and new contract. Record which claims each test supports.

### Materials without code

Assign independent questions to different reviewers according to purpose. For complex or consequential plans separate coverage, executability, testability and design where applicable. Keep the testability phase above. A proposed solution can be evaluated before implementation.

| Material | Questions to distribute |
|---|---|
| Brief | Does it match the user's goal? Can a fresh implementer distinguish required outcomes, boundaries and exceptions? |
| Plan or task cards | Does every obligation have an owner? Can a fresh worker execute with the given dependencies and inputs? Which recorded false successes would pass acceptance? Do outputs compose, including joint acceptance? Does the design hold under its actual constraints? |
| Research or comparison | Are sources, selection and data reliable? Is the method reproducible? Do the conclusions survive alternative explanations and uncertainty? |
| Architecture | Which assumptions are supported? What realistic change or operating condition defeats the choice? Which observation would decide the key uncertainty? |
| Instructions or skill | Can a fresh agent apply the instructions to a new case? Does it recognize boundaries and avoid a plausible false success? |

## Reconcile the original

After each independent conclusion is recorded, release the full original to that reviewer. Hold other reviewers' conclusions until their independent work is recorded. Keep the original result and the follow-up distinct.

> Check the complete unchanged original, including deferred passages. Verify their effect on meaning, execution, test selection and coverage. State what changed in your assessment and identify any newly material conditions outside the original conclusion.

## Targeted assignments

Use separate fresh reviewers. These assignments receive the specified evidence and do not count as blind discovery.

**Previous findings.** Give the prior IDs, history, versions, original criteria and evidence to the history reviewer only.

> On the pinned current version, check open, newly corrected and materially affected items within scope. Verify whether the cause remains, repeat the scenario under comparable conditions and test adjacent valid behavior. For written or design findings check the original grounds. Retain previous dispositions unless new evidence undermines them. Return each ID, version, observation, disposition and limits. Return any new or persisting failures to the coordinator.

**Confirmation.** Give the applicable requirement, exact version, conditions and reproduction for each assigned case within the confirmation limits. A batch may cover other reviewers' observations on one version.

> Derive the expectation yourself from the contract. Safely repeat each case on this exact version and record each outcome separately, including intermittent evidence and inconclusive attempts. Report any distinct new failure separately with its evidence and limits. Never delegate. Stop after returning the results.

**Dispute.** Give the requirement, version, factual observations on both sides, conditions and competing predictions without preferences or votes.

> Establish whether the claims concern the same situation. Independently test the observation that would distinguish them. Give your evidence, conclusion and remaining uncertainty. Flag newly observed failures separately.
