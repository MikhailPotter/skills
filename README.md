# Engineering Workflow Skills

Start with a bug report, a feature request or a question about a codebase. These five skills help a coding agent investigate the issue, agree on a testable outcome with you, plan the work and verify the result. You choose which stages to run. You can also ask for an independent review of existing work.

## Install

From your project root, with Node.js and npm installed, run the following commands. Choose your agent and **Project** scope if prompted.

```sh
npx skills@latest add MikhailPotter/skills --skill "*"
npx skills@latest list
```

Look for `brainstorm`, `plan`, `execute`, `review` and `independent-review`. Use an agent that can launch separate reviewers in fresh contexts. If a required reviewer is unavailable, the agent reports the gap and leaves the check open.

**For versioned briefs, plans and execution**, use macOS or Linux with Python 3.9+, SQLite support and PyYAML 6. Check the Python environment your agent uses.

```sh
python3 -c 'import sys, sqlite3, yaml; print(sys.version, sqlite3.sqlite_version, yaml.__version__)'
```

If PyYAML is missing, run `python3 -m pip install 'PyYAML>=6,<7'` in that virtual environment. The skills do not install Python dependencies. An investigation that ends with an answer and a standalone review need no journal.

## Try it on a bug

Open a chat in the project. The examples use `$skill` mentions. If your agent uses a menu, select the named skill there. Send each message after reading the previous result, using the revision IDs the agent actually presents.

```text
$brainstorm I saved Europe/Paris in Settings. After a refresh, the time zone showed UTC again. Help me define the fix.
```

The agent checks the project and asks about choices that could change the outcome. For example, does the reset happen after Settings confirms the save? A brief might require that after confirmation, refreshing Settings under the same account still shows Europe/Paris.

```text
$plan I accept brief r1. Plan the fix and include a regression test for the refresh case.
```

Read the proposed approach, task cards and checks. If the plan covers the right work, choose one task, several tasks or the whole plan.

```text
$execute I accept plan p1. Execute the whole plan and show whether the saved time zone survives a refresh.
```

**Acceptance alone stops the stage.** You can accept a revision and request the next step together, as above. Answering a question settles only that question. Verification leaves the final decision with you. Publication and deployment require separate instructions.

[Follow a lost editor draft through planning, execution and review](docs/workflow.md).

## Choose a skill

| Skill | When to use it | What you get |
|---|---|---|
| [Brainstorm](skills/brainstorm/SKILL.md) | Diagnose a symptom, compare options or define a change. | An evidence-based answer, or a brief with scope and acceptance examples for your decision. |
| [Plan](skills/plan/SKILL.md) | Turn an accepted brief into a technical approach. | A versioned plan with task cards, dependencies and checks. |
| [Execute](skills/execute/SKILL.md) | Carry out or resume selected work from an accepted plan. | Changes, independent checks and evidence for the delivered version, or a checkpoint with remaining obstacles. |
| [Review](skills/review/SKILL.md) | Audit a brief, plan, library or change, including work created outside this workflow. | A read-only report on a specific version, with findings, evidence and limits. |
| [Independent review](skills/independent-review/SKILL.md) | Check a focused question such as whether retries preserve order. | Independent observations within that scope. This helper also supports checks inside other stages. |

## Keep work across sessions

Use **one private SQLite journal per project** on a local disk. All chats and worktrees share its absolute path and the same skill release. In Git the default is `engineering-work.sqlite` in the common Git directory. Outside Git, choose a stable private directory outside replaceable work copies. Keep each revision accessible to all workers. Give a new chat the topic ID, journal path, revision locations and the work you want it to resume.

Give concurrent workers distinct physical directories. On case-insensitive filesystems, paths differing only in capitalization can point to the same directory and escape the journal's conflict check. Use one consistent spelling for each path. The [journal guide](skills/execute/references/journal.md) explains how cooperating agents record decisions, reconcile interruptions and verify assignments.

## Upgrade from v0.1.0

`brainstorm` replaces `problem`. Pause active work, preserve existing handoffs and rerun the [installation command](#install) for all five skills. Retire the old `problem` skill from the same installation scope and update any saved prompts. Check the skill list before resuming.

Bring the previous brief, decisions, plan and evidence to Brainstorm. The agent can reuse a verifiable accepted brief. If its wording or acceptance is uncertain, review and accept a new revision. Ask Plan to reconcile earlier work and prepare the current package. Accept it and explicitly assign the remaining work. An old handoff alone cannot authorize execution. See the [release notes](RELEASE-NOTES.md).

## Feedback and contributions

For installation issues, [open an issue](https://github.com/MikhailPotter/skills/issues) with your agent, the output of `npx skills@latest --version`, the command and the observed result. Remove private details first.

Before submitting a pull request, run `python3 scripts/check-install.py` from your checkout with Git, Node.js, npm and the Python environment described above.

## License

Released under the [MIT License](LICENSE).
