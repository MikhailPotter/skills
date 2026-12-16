# Walk through a draft-saving issue

A writer refreshed the editor and lost the last paragraph. This example follows one possible investigation. Use the actual topic, revision and task IDs your agent returns.

## Define the promise

```text
$brainstorm A writer lost their last paragraph after refreshing the editor. Help me define the fix.
```

The agent checks how the editor signals a save and asks whether the writer saw *Saved* before refreshing. That detail separates a broken save confirmation from recovery of an unfinished edit. Suppose the writer confirms they saw *Saved*, and you exclude recovery while a save is still in progress.

The agent can now present a brief for topic `draft-saving`, revision `r1`. Its main check might read as follows.

> Add a distinct paragraph to an existing draft. Wait for *Saved* and immediately refresh the same draft. The restored text must include the exact paragraph. A refresh while the editor still shows *Saving* is outside this request.

If you only wanted a diagnosis, ask Brainstorm to explain where the text was lost and stop with the evidence. That investigation requires no brief or journal.

## Decide whether to plan

```text
$plan I accept draft-saving brief r1. Prepare a plan for the acknowledged-save case.
```

Suppose the agent reproduces the failure with a delayed server response. The editor shows *Saved* as soon as it sends the request. Refreshing then reads the previous version. The agent proposes plan `p1` with a single task, `T1`, to tie confirmation to the acknowledged edit and add a regression test.

The test holds the response open, checks that the editor still shows *Saving*, then releases the response. As soon as *Saved* appears, the test reloads the draft and compares its contents with the original edit. This catches a premature confirmation even when a fast server would hide the defect.

Review the [plan](../skills/plan/assets/plan.md) and [task card](../skills/plan/assets/task.md) formats if you want to understand the handoff. The agent preserves the accepted `brainstorm.md`, proposed `plan.md` and `tasks/T1.md` together. Your decision goes into the [shared journal](../skills/plan/references/journal.md) separately, so the files you read stay unchanged.

## Assign the work

```text
$execute I accept plan p1 for draft-saving. Execute the whole plan and show the result of the delayed-response test.
```

For one card the primary agent implements the change. For several cards it coordinates distinct implementers and checks dependencies before dispatch. If your selection needs work outside it, the agent explains the available choices and waits for your decision.

Suppose the editor also shows *Saved* for changes queued offline. Does that promise require local recovery after refresh? If the brief leaves this unresolved, Execute pauses affected work and continues independent checks where possible. You can ask Brainstorm to revisit the promise. If the promise holds and only the approved design needs to change, ask Plan to revise it. Accept the revised inputs and explicitly assign the work again.

## Check the result

Execute runs the author's checks and arranges independent review of the exact result. One reviewer tries the writer's sequence. Another inspects the implementation and failure paths. A test reviewer checks whether the regression test would catch the original failure.

Suppose a reviewer types a second paragraph before the first save returns. If the first response marks both paragraphs *Saved*, refreshing can still lose the second one. Execute batches in-scope blockers and checks the fixes and affected paths on the new version. A change to shared save ordering with uncertain impact requires full review. Each mandatory role assesses the current result. The default budget allows three corrected submissions per logical task. A remaining blocker stops verification and the handoff explains what would allow work to resume. The handoff identifies the verified version, evidence and remaining limits. A missing required check keeps verification open.

## Request a separate audit

You can start [Review](../skills/review/SKILL.md) directly on an existing change, even without a brief, plan or journal. Identify the version, comparison base and decision you need help making.

```text
$review Review the current editor PR against its base for release readiness. Pay special attention to overlapping saves.
```

“Especially” prioritizes a concern within a full review. “Only” limits both the checks and the verdict. For a single question, try the [focused review helper](../skills/independent-review/SKILL.md).

```text
$independent-review Check only whether an earlier save response can mark a later edit as saved on this revision.
```

Review leaves the change and execution records untouched. To request corrections, give Execute the report and identify the authorized work. For a re-review, supply the earlier report and corrected version. Review checks open, corrected and affected prior findings first and then reassesses the full change unless you explicitly narrow the scope.
