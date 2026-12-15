# Release notes

## v0.2.0

- `brainstorm` replaces `problem`. Ask a standalone question or agree on a brief before planning.
- `plan` creates independently verifiable tasks, explicit dependencies and acceptance checks.
- `execute` handles a single task or coordinates a set of ready tasks. The local journal tracks assignments, changed inputs and verification.
- `review` works independently on a branch, a proposed change or a defined subject. `independent-review` provides the shared review procedure.

### Upgrading from v0.1.0

Install all five skills together in a fresh scope or back up your previous installation before replacing it. Retire the old `problem` entry in that scope. Finish ongoing work with the old version or re-establish and accept the brief and plan before using the new execution workflow. Existing handoffs are not automatically imported.

For tracked work, use macOS or Linux with Python 3.9+, SQLite and PyYAML 6. Use a single local journal per project and distinct physical work directories for concurrent tasks. Paths differing only by letter case may refer to the same directory. Check before assigning work. The journal coordinates cooperating agents. It cannot authenticate participants or evaluate the substance of evidence.

## v0.1.0

The first release packages Problem, Plan, Execute, and Review together with their shared independent review helper. Each stage produces a Markdown handoff that can be used in a fresh conversation.

If you installed the initial five skills from `main`, the skill files are identical in this release. Existing plans and handoffs need no migration.

The [installation guide](README.md#install) includes a command to list the installed skills and a draft-saving example. The repository now includes an MIT license and checks pull requests by installing their contents into an empty project.
