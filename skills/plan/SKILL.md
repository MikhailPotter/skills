---
name: plan
description: Create or revise an engineering plan from an accepted brainstorm brief when the user requests planning. Choose a technical approach and deliver versioned task cards, dependencies and consumer acceptance checks.
---

# Plan

Use the user's language for discussion and deliverables. Keep machine-readable keys, IDs and literal inputs intact. Work through technical choices and internal reviews within the planning request. Leave product changes to a separately requested execution stage.

## Establish the accepted input

Identify the topic, the exact brainstorm revision and the user's acceptance. Follow [journal instructions](references/journal.md) with the [local CLI](scripts/journal.py) to check the shared record across sessions. A user can accept an identified brief and request planning together. Agreement on individual answers, a research report or an audit alone cannot establish that input.

Find missing evidence in available sources first. If the named revision is stale, ambiguous, unaccepted or incomplete, explain the discrepancy and the condition for proceeding. Never silently substitute another revision or plan a partial brief. If a new fact changes a consumer promise or requires a product decision, preserve the work, identify the affected requirement, version and consequences, and wait for the user to return to brainstorm.

## Choose one approach

Trace the consumer's path to the deciding rule and back to the observed result. Check hidden consumers, existing guarantees, project conventions, analogous code and tests. For a new project start with the first consumer scenario. Record the [project baseline](references/handoff.md) and reuse evidence only where its assumptions still hold.

Start with the simplest viable approach. Use [technical decisions](references/decisions.md) for nontrivial mechanisms, complex conditions, transitions, dependencies or uncertain feasibility. Assess **every new dependency**, even a prescribed one. For consequential choices obtain independent sketches before choosing and a separate independent critique. Test the deciding assumption. If substantial work is still needed to determine feasibility, offer only a bounded research plan.

## Write the package

Even for one task, save the accepted `brainstorm.md`, [plan.md](assets/plan.md) and a [task card](assets/task.md) at `tasks/<ID>.md` per result together in an accessible project location. Copy and adapt the templates, translate headings and remove prompts and inapplicable sections. For a compact brief accepted in chat, write exactly the accepted UTF-8 text with no added markup or newline and verify the transfer against the acceptance record. Keep approval and execution state separate from these files.

Follow [task and graph rules](references/cards.md). Start with one independently testable result. Link every requirement to a card and overall check, and every card back to a requirement or necessary input. Reconcile the graph with the YAML, including external inputs, checks before assignment, overlapping edits, shared resources and integration.

## Challenge the plan

Use the [independence procedure](references/independence.md) for every independent pass. For a complex or high-consequence plan assign each question below to a different reviewer in a fresh context.

- **Coverage** — Which accepted scenario was lost or obligation added?
- **Executability** — Can a new worker obtain every input, perform the task and hand it off without hidden context or conflicting work?
- **Testability** — Have the reviewer first record expected outcomes and concrete ways to pass while breaking the promise, using only the accepted brief and necessary primary sources. Only then show the exact plan, cards and proposed checks. Map each scenario to a check that detects it or record a gap.

For a significant decision or premise also check solution quality. Reuse an independent design assessment only while the choice and its basis still apply. Keep earlier assessments out of initial judgments, then reconcile the complete originals. For research, assess the question, method, distinguishing observations, stopping conditions and deliverable within that scope.

Check objections against facts. Record grounds for dismissals and give unresolved material disputes to a fresh reviewer. Correct confirmed defects and repeat affected checks without a fixed round limit. When progress stalls, change the hypothesis or method. Test any shared premise of failed attempts on a distinguishing case before trying another similar fix.

## Present the revision and stop

Follow [handoff and revision rules](references/handoff.md) before presentation and again on acceptance. Give the exact revision and paths, decision and rationale, review limits, first possible tasks and outstanding inputs. Keep the plan in draft while required checks or decisions within scope remain open. Explain the specific gap and how to resume.

Record explicit acceptance separately. Wait for a user request identifying what to execute. The user can give both instructions in one message. A replacement never resumes an earlier assignment automatically.
