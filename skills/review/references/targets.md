# Pin the reviewed material

Use the narrowest reproducible identity that covers the entire request. Record the repository or source, exact snapshot, relevant environment and comparison basis. A branch name, timestamp or release label may move. Give all reviewers access to the same immutable contents at the appropriate disclosure phase. Use permitted isolated copies when necessary. Verify identity before and after the checks.

## Merge and pull requests

1. Resolve the project and MR or PR from its URL or unambiguous project-local number. Use authorized read access to retrieve the actual request metadata, target branch, target revision, comparison base and source head, including the source repository for a fork. Keep approvals, comments and prior review history out of the initial independent assessment.
2. Identify the requested diff version. Prefer the host's exact base and head for it. If reconstructing locally, verify both tips and the comparison semantics. For a branch contribution use its verified common ancestor with the target when applicable. Distinguish that base from the current target tip and any synthetic merge commit. If the assignment could refer to different comparisons, ask before choosing.
3. Verify coverage of the full diff, including pagination, truncation, renames, deletions, binary or generated artifacts and relevant dependency changes. Inspect the exact trees as needed. Keep unrelated local edits out. If necessary and authorized, obtain the pinned objects in a disposable repository. Do not switch, reset or update the user's branches or substitute a similar branch for an unavailable request.
4. Evaluate changes against the comparison base. Use the actual combined snapshot for claims about integration. If the request advances, label the reviewed commit and any stale conclusions. To assess the updated result, pin it and review that version separately.

For a named branch verify the exact remote or local ref intended by the user. For “review changes” with several plausible scopes distinguish branch changes, outstanding local work and their union.

## Local changes

Use read-only Git inspection, for example `git --no-optional-locks status --porcelain=v2 --untracked-files=all`, alongside exact revisions. Disable external diff helpers and text conversion when checking raw changes. Diffs alone can omit new files, content behind pointers or a partially staged version.

| Request | Material to preserve |
|---|---|
| Staged only | The index relative to its base. Use the indexed blobs for reading and testing, including partially staged files. Exclude working-tree edits. |
| Unstaged only | Working files relative to the index. Resolve the intended treatment of new files if material and unclear. |
| All uncommitted changes | Base, index and working-tree transitions, deletions and relevant new files. Review the actual resulting state and distinguish staged content subsequently changed or undone. |
| Branch plus local work | Agreed branch comparison plus the selected local layers. Verify the resulting combined tree. |

Identify unresolved merges, nested repositories or missing content that prevent a reproducible snapshot. For mutable files, bind relative paths and contents with a verified manifest or equivalent snapshot, preserving relevant modes and links. Confirm no drift during capture. If the object changes, retain only evidence tied to the version actually checked.

## Documents, packages and existing projects

Pin the exact document set, supporting inputs and decisions. For a plan include relevant cards, original brief, contracts and rules when available. Distinguish the version requested for historical review from the currently applicable one. A record of approval is historical evidence. Check actual text and applicability. Evaluate proposals on assumptions, consequences, consistency and verifiability.

For a release identify the exact distribution channel, version, content identifier where available, environment and supported consumers. Apply the [external consumer assignment](reviewer-briefs.md#package-checks). Keep evidence for source, local packaging and the distributed artifact distinct.

Assess a current state against all material obligations in scope regardless of defect age. Assess a change for its causal contribution, including increased impact and newly reachable failures. A longstanding defect may block release while remaining unrelated to an MR. State both conclusions if both were requested. Attribution requires a comparable baseline.
