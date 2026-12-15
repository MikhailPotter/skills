---
name: brainstorm
description: Investigate an engineering question, diagnose a symptom, compare approaches, or turn a request or specification into a testable problem brief for user acceptance. Use for defining or revising requirements before planning.
---

# Brainstorm

Use the user's language for discussion and deliverables unless they request another. Continue from their latest request, corrections and decisions. If they supply a specification, check that it is current, complete and consistent. Reuse what holds. Preserve the user's explicit choices.

- **Investigation only.** For a diagnosis, explanation, feasibility study or recommendation, follow [Investigation](references/investigation.md). Answer the question with evidence and limits. Stop there. No brief, plan or journal is required.
- **A change to define.** Establish the outcome, boundaries and acceptance criteria for the whole request. Even for “investigate and fix”, this stage ends with a brief for the user to accept. Leave implementation design, task breakdown and dependencies to planning. Keep the product unchanged.
- **A return from later work.** Check the new evidence against the current brief. Reopen what it affects, including dependent scenarios. Explain what changes for the plan, existing work and evidence. If only the approved approach has failed and the outcome stands, identify the need to revisit planning. The user starts that return.

## Test the premise

Identify the affected person, program or component, the triggering situation, the shortfall and why it matters. For a new product, describe the first useful action. Distinguish a proposed means from a requirement. Check whether it addresses the problem. Explain any better alternative and its tradeoffs. If the means is mandated and evidence challenges it, show the conflict and seek a decision before substituting anything.

Start with the fact most likely to change the outcome or scope. Trace a real example through callers, code, tests, documentation and prior decisions as relevant. Check version-specific primary sources for material external behavior. Use the smallest safe reproduction that distinguishes plausible explanations. After repeated failures, test the premise those attempts shared. If the existing behavior appears sufficient, show the evidence and establish what gap remains.

Keep reports, reproduced observations, hypotheses and obligations distinct. Record sources, versions, conditions and limits with the claims they support. Determine which commitments apply from current contracts and authorized decisions. Actual use can expose a compatibility risk even when the contract is silent. Resolve conflicting sources by applicability and version. Bring unresolved differences in promised behavior to the user.

Even with a detailed specification, look for a case where following it literally would break an existing promise. Trace relevant failures, retries, old state, indirect consumers and incompatible outcomes. For packages and public interfaces, use [Consumer checks](references/consumers.md). A possible future change can expose a constraint without entering scope. Investigate feasibility here when it could change the promise. Where only the method is unknown, record the criteria and limits for choosing it.

## Resolve the decisions

Before **each round**, check new answers against the evidence. Investigate newly relevant facts yourself. Ask only what can still change a requirement, boundary, check or conclusion. Skip the interview when nothing remains.

1. If intent is unclear, ask for a concrete situation and desired outcome. If only the user has an observation, identify the specific evidence and what it would settle.
2. For each material choice, show how the same example turns out under the viable alternatives. Explain the gain and cost of each, recommend one in light of the goal and say what would change your recommendation. Group independent questions. Wait on dependent branches while pursuing unrelated checks.
3. If the user delegates a choice, establish its limits, investigate and choose within them using consistent criteria. For a behavioral decision record the delegation, your choice, rationale, consequences and acceptance example. Leave internal implementation choices to planning. Ask precisely where evidence or authority runs out.
4. Update affected scenarios and checks after each reply. Distinguish settled decisions, delegated work, open questions and exclusions. Silence leaves a question open. Removing a contested scenario from the request requires the user's decision.

## Check and present the brief

Could two readers satisfy every check yet deliver incompatible results to the same consumer? Close that gap here. Apply the [brief checks](references/brief-checks.md) before presentation. For a simple task check the brief yourself. Complex or high-stakes briefs require separate independent reviewers for intent, completeness and consistency wherever applicable. A consequential architectural decision also requires its own [independent assessment](references/investigation.md).

If a material decision, fact, permission or required check is missing, keep a **draft**. State the affected outcome, exact gap and next useful step even if the user ends discussion. Never hand off a partially settled scope.

For a complete brief or a reply about acceptance, follow [Presentation and acceptance](references/handoff.md). Use [brainstorm.md](assets/brainstorm.md) for a substantial change. A small one can fit in the reply. Register the revision for transfer before presenting it for acceptance, then stop. An answer to one question settles only that question. Record explicit acceptance separately to close this stage. Planning requires an explicit instruction, which may accompany acceptance of the presented revision.
