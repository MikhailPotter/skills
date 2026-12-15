# Presentation and acceptance

## Prepare one self-contained revision

For a substantial engineering request, copy and adapt [the template](../assets/brainstorm.md) as `brainstorm.md` in a writable location for this work. Follow the user's or project's location convention. Keep earlier snapshots intact. Translate the headings and text, remove prompts and omit irrelevant sections. State the actual decisions so the reader need not recover the conversation. Include sources for rechecking facts. If file creation is unavailable, preserve the complete text in the reply and identify the remaining transfer step.

For a small request, a compact, clearly delimited Markdown passage in the reply can carry the same substance. Keep any surrounding discussion outside that passage. The following example uses hypothetical sources and observations.

> **Catalog 2.0 · empty result example · r1 · awaiting acceptance**
>
> The quickstart reader sees `null` for an empty catalog in the first example of `docs/start.md`. The 2.0 contract in `docs/items.md` specifies `[]`. Calling `client.items()` on an empty test catalog with the 2.0 package returned `[]`.
>
> The user requests only a correction to that example. The example must show `[]` and match the actual call on the empty catalog. Reject a result that still shows `null` for that case, changes the nonempty example or changes the API.
>
> The author checked the request, both examples and the contract against the observed result. No behavioral change or unresolved decision remains.

## Register the handoff

Read [the journal procedure](journal.md) and use the bundled [journal helper](../scripts/journal.py) for the following operations. Keep the content, human decision and authorization to start work separate.

1. When preparing a brief for transfer, register a stable topic ID in the project's shared local journal. Reuse an existing record for the same topic. Verify its current revision and generation. Never infer identity from a similar title or recent timestamp. For an accepted brief brought from another conversation, verify the exact text and evidence of acceptance before relying on it.
2. Freeze the exact revision, including relative path and contents. For a compact brief preserve the precise passage as UTF-8. Its transfer to `brainstorm.md` must add no formatting, translation or trailing newline. Bind that text and its file identity to the separate acceptance record.
3. Before presenting a **replacement** for a registered topic, even before first execution, register the pending decision against the current version and suspend old assignments from being issued or accepted. If this fails, keep the replacement in draft. A draft discussion alone leaves the accepted version in force.
4. Present the actual outcome, constraints and acceptance examples, with the exact revision and access to the full snapshot. Show what a replacement supersedes and what stays in force. Wait for the user's decision.

## Interpret and record the reply

- **A specific answer** settles that issue alone. “Accept r1, but change the failure behavior” requests a revision. Update the brief and repeat affected checks. Earlier assent does not cover changed terms.
- **Unambiguous acceptance** of a complete presented revision closes brainstorm. Record the user's decision and its source immediately in the same journal against that exact snapshot, even when no further work is requested. Leave the snapshot untouched, including its historical status. Supply the topic ID, snapshot location and pointer to the separate confirmation for a future conversation.
- **A replacement accepted** changes the active revision and generation atomically against the expected predecessor. Previous plans and assignments no longer authorize work. Notify reachable affected workers, preserve prior results and identify the evidence to reassess. If the user rejects the replacement, clear the matching pending decision and recheck authority.
- **Explicit instruction to plan** may accompany acceptance or follow it. An already accepted current brief needs no second acceptance. If a named revision is ambiguous, stale or inconsistent with the record, establish the discrepancy and resolve it before proceeding. Never silently substitute another revision or automatically resume execution.

If a shared write fails, preserve the exact decision, event identity and expected predecessor for recovery. Report the synchronization gap and pause reachable affected workers. Reconcile with the shared record before retrying or continuing. A private note cannot establish shared currency. Do not accumulate unrelated project memory.
