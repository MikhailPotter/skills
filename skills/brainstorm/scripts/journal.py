#!/usr/bin/env python3
"""Transactional local coordination for one shared project, across worktrees."""
import argparse
import json
from pathlib import Path
import re
import sqlite3
import sys
from datetime import datetime, timezone

try:
    sys.dont_write_bytecode = True
    from cards import load_bundle
    from task_graph import (
        require,
        string,
        encoded,
        sha,
        stamp,
        allowed,
        inputs_for,
        output_taints,
        projection_error,
        stop_consumers,
        view,
        check_run,
        pending_updates,
        sync_updates,
    )
except ModuleNotFoundError as e:
    if __name__ != "__main__":
        raise
    print(
        json.dumps(
            {"error": f"{e}. Use Python 3.9+ with PyYAML 6 and all bundled sibling modules."}
        )
    )
    sys.exit(2)

READS = {"status", "history", "inspect", "card"}
ACTIONS = READS | {
    "offer",
    "decide",
    "grant",
    "withdraw",
    "claim",
    "resume",
    "submit",
    "revise",
    "verify",
    "block",
    "release",
    "reopen",
    "reserve",
    "free",
    "challenge",
    "confirm",
    "clear",
    "sync",
    "finish",
    "recheck",
    "enter",
    "leave",
}


def now():
    return datetime.now(timezone.utc).isoformat()


def unique(entries):
    obj = {}
    for key, value in entries:
        require(key not in obj, f"duplicate field {key}")
        obj[key] = value
    return obj


def snapshot(req):
    root = Path(string(req, "root")).resolve(strict=True)
    require(root.is_dir(), "expected document directory")
    stage = req.get("stage", "plan")
    require(stage in ("brief", "plan"), "expected stage brief or plan")
    if stage == "plan":
        return root, load_bundle(root)
    path = root / "brainstorm.md"
    require(path.is_file() and not path.is_symlink(), "need regular brainstorm.md")
    raw = path.read_bytes()
    require(
        raw.decode("utf8").strip() and b"\0" not in raw, "expected nonempty UTF-8 text without NUL"
    )
    return root, {"brief": sha(raw), "digest": sha(raw)}


def fresh():
    return dict(
        generation=0,
        pending=None,
        brief=None,
        plan=None,
        digest=None,
        grants={},
        challenges={},
        publications={},
        corrections={},
        cards={},
        results={},
        attempts={},
        current={},
        stale={},
        updates={},
        blocked={},
        grants_finished={},
        holds={},
        next_update=1,
    )


def owner_locks(db):
    return {
        name: dict(topic=t, task=k, actor=a)
        for name, t, k, a in db.execute("SELECT name,topic,task,actor FROM locks")
    }


def lock(db, s, task, actor, phase):
    group = [r for r in s["cards"][task]["resources"] if r["phase"] == phase]
    require(group, "no resources for this phase")
    for item in group:
        name = item["id"]
        row = (name, s["topic"], task, actor)
        existing = db.execute("SELECT * FROM locks WHERE name=?", (name,)).fetchone()
        require(not existing or existing == row, f"resource busy {name}")
        db.execute("INSERT OR IGNORE INTO locks VALUES(?,?,?,?)", row)


def unlock(db, s, task):
    db.execute("DELETE FROM locks WHERE topic=? AND task=?", (s["topic"], task))
    s["holds"].pop(task, None)


def decision(s, op, req):
    if op == "offer":
        require(not s["pending"], "another offer is pending")
        root, bundle = snapshot(req)
        stage = string(req, "stage")
        require(bundle["digest"] == string(req, "digest"), "offered bytes changed")
        if stage == "plan":
            require(bundle["brief"] == s["brief"], "brief not active")
            require(bundle["plan"] not in s.get("used", []), "use a new plan ID")
        else:
            require(bundle["brief"] != s["brief"], "brief already accepted")
        s["pending"] = dict(
            stage=stage,
            root=str(root),
            digest=bundle["digest"],
            offer=req["event"],
            checks=string(req, "checks"),
        )
        return s["pending"]
    pending = s["pending"]
    require(pending and pending["offer"] == string(req, "offer"), "offer not current")
    require(type(req.get("accept")) is bool, "accept must be boolean")
    consent = string(req, "decision")
    if req["accept"]:
        require(not s["attempts"] and not s["holds"], "stop and reconcile outstanding owners first")
        root, bundle = snapshot(pending)
        require(
            bundle["digest"] == pending["digest"],
            "changed offer, restore exact bytes or record a confirmed rejection before a new offer",
        )
        old = s.copy()
        s.clear()
        s.update(
            fresh(),
            topic=old["topic"],
            generation=old["generation"] + 1,
            root=str(root),
            brief=bundle["brief"],
            used=old.get("used", []),
            next_update=old["next_update"],
            challenges=old["challenges"],
            publications=old.get("publications", {}),
            corrections=old.get("corrections", {}),
        )
        s["brief_consent"] = consent if pending["stage"] == "brief" else old["brief_consent"]
        if pending["stage"] == "plan":
            require(bundle["brief"] == old["brief"], "obsolete brief")
            s.update(bundle, plan_consent=consent)
            s["used"].append(s["plan"])
        s["reopen"] = {}
    s["pending"] = None
    return dict(brief=s["brief"], digest=s["digest"], plan=s["plan"], generation=s["generation"])


def require_independent(s, attempt, actor, *others):
    """Check recorded participants. The organizer verifies identity and actual exposure."""
    publication = s["publications"][attempt]
    excluded = set(publication.get("participants", ()))
    excluded.update(others)
    excluded.add(publication["author"])
    require(actor not in excluded, "independent checker required")


def objections(s, op, req):
    if op == "challenge":
        task = string(req, "task")
        output = string(req, "output")
        result = s["publications"].get(string(req, "producer"))
        require(
            result and result["logical"] == task and output in result["outputs"],
            "unknown published output",
        )
        issue = dict(
            task=task,
            output=output,
            producer=result["attempt"],
            value=result["outputs"][output],
            actor=req["actor"],
            author=result["author"],
            source=string(req, "source"),
            evidence=string(req, "evidence"),
            state="open",
        )
        s["challenges"][req["event"]] = issue
        active = s["results"].get(task, {})
        if active.get("outputs", {}).get(output) == issue["value"]:
            active.setdefault("epochs", {})[output] = req["event"]
            stop_consumers(s, req["event"])
        return issue
    issue = s["challenges"][string(req, "issue")]
    require(issue["state"] != "cleared", "issue already cleared")
    result = s["results"].get(issue["task"], {})
    historical = result.get("outputs", {}).get(issue["output"]) != issue["value"]
    require_independent(s, issue["producer"], req["actor"], issue["actor"])
    if not historical:
        require_independent(s, result["attempt"], req["actor"])
    issue.update(
        state="confirmed" if op == "confirm" else "cleared",
        checker=req["actor"],
        conclusion=string(req, "evidence"),
    )
    if op == "clear":
        # An old consumer may be reinstated only after separate evidence of applicability.
        string(req, "control")
        if historical:
            return issue
        result.setdefault("epochs", {})[issue["output"]] = req["event"]
        affected = set()
        for t in s["order"]:
            if t == issue["task"]:
                continue
            c = s["cards"][t]
            direct = issue["output"] in c["depends_on"].get(issue["task"], [])
            if direct or affected.intersection(c["depends_on"]):
                affected.add(t)
                if t in s["results"] and t not in s["current"]:
                    s["stale"][t] = "recheck"
        stop_consumers(s, req["issue"])
    return issue


def review_scope(s, run, integrated):
    """Include logical predecessors even when an update produced their current outputs."""
    logical = s["cards"][run["task"]].get("target", run["task"])
    combined = integrated or s["cards"][logical]["kind"] == "integration"
    authors = {run["actor"], run["coordinator"]}
    seen, pending = set(), [logical]
    while pending:
        task = pending.pop()
        if task in seen:
            continue
        seen.add(task)
        authors.update(s.get("contributors", {}).get(task, []))
        if task in s["results"]:
            authors.add(s["results"][task]["author"])
        if combined:
            pending.extend(s["cards"][task]["depends_on"])
    return combined, authors


def validated_reviews(s, req, run):
    reviews = req.get("reviews")
    require(isinstance(reviews, dict) and len(reviews) >= 2, "need separate independent reviews")
    roles = req.get("roles")
    require(
        isinstance(roles, list)
        and len(roles) == len(reviews)
        and all(isinstance(role, str) and role.strip() for role in roles)
        and set(roles) == set(reviews),
        "role coverage mismatch",
    )
    if req.get("code") is True:
        require({"behavior", "engineering"} <= set(roles), "code requires behavior and engineering")
    require(type(req.get("code")) is bool, "declare code true or false")
    risk_roles = {
        "tests": "tests",
        "behavior": "tests",
        "public": "consumer",
        "high": "challenge",
        "integrated": "end_to_end",
    }
    risks = req.get("risks", [])
    require(
        isinstance(risks, list) and all(t in risk_roles and risk_roles[t] in roles for t in risks),
        "mandatory risk role missing",
    )
    combined, reviewers = review_scope(s, run, "integrated" in risks)
    if combined:
        require("end_to_end" in roles, "integration requires an independent end_to_end review")
    for role, record in reviews.items():
        name = string(record, "agent")
        require(name not in reviewers, "reviewer must be independent and distinct")
        reviewers.add(name)
        require(
            record.get("verdict") == "PASSED" and record.get("version") == run["version"],
            "need passing reviews on exact version",
        )
        string(record, "record")
    for field in ("coverage", "acceptance", "disclosure", "report"):
        string(req, field)
    if run.get("round", 1) > 1:
        string(req, "prior_check")
    return sorted(reviewers)


def delivery_context(s, grant):
    """Bind the final check to the delivered versions and their transitive basis."""
    scope = s["grants"][grant]["scope"]
    pending = list(s["order"] if scope == "*" else scope)
    results = {}
    while pending:
        task = pending.pop()
        logical = s["cards"][task].get("target", task)
        if logical in results:
            continue
        results[logical] = s["results"].get(logical)
        pending.extend(s["cards"][logical]["depends_on"])
    return stamp([s["digest"], s["generation"], grant, scope, results])


def status(db, s, req):
    report = {
        k: s.get(k)
        for k in (
            "topic",
            "generation",
            "pending",
            "brief",
            "plan",
            "root",
            "digest",
            "brief_consent",
            "plan_consent",
            "grants",
            "holds",
        )
    }
    report["disputes"] = {k: v for k, v in s["challenges"].items() if v["state"] != "cleared"}
    if not s["plan"]:
        return report
    try:
        report["bundle_matches"] = load_bundle(Path(s["root"]))["digest"] == s["digest"]
    except (ValueError, OSError) as exc:
        report.update(bundle_matches=False, bundle_error=str(exc))
    locks = owner_locks(db)
    report["corrections"] = s["corrections"]
    if "task" not in req and req.get("grant") in s["grants"]:
        report["delivery_context"] = delivery_context(s, req["grant"])
    if "task" in req:
        report["task"] = view(s, string(req, "task"), req, locks)
    else:
        report["tasks"] = {}
        for task in s["cards"]:
            row = view(s, task, req, locks)
            report["tasks"][task] = {
                k: v
                for k, v in row.items()
                if k
                in (
                    "state",
                    "missing",
                    "deferred",
                    "update",
                    "challenges",
                    "authorized",
                    "assignment",
                )
            }
    return report


def check_workspace(db, workspace):
    # The caller holds BEGIN IMMEDIATE. Topic assignment cannot change during this scan.
    requested = Path(workspace).resolve()
    for (raw,) in db.execute("SELECT data FROM topics"):
        for run in json.loads(raw)["attempts"].values():
            require(Path(run["workspace"]).resolve() != requested, "work copy already in use")


def assign(db, s, op, req, locks):
    task, actor, grant = req["task"], req["actor"], req["grant"]
    auth = s["grants"][grant]
    coord = auth["actor"]
    scope = s["order"] if auth["scope"] == "*" else auth["scope"]
    if len(scope) == 1:
        require(actor == coord, "single-card grant belongs to its primary agent")
    else:
        require(actor != coord, "multi-card coordinator cannot implement")
        workers = auth.setdefault("workers", {})
        require(workers.get(actor, task) == task, "use a separate worker per card")
        workers[actor] = task
    c = s["cards"][task]
    require(task not in s["attempts"], "already assigned")
    v = view(s, task, req, locks)
    require(
        not v.get("update")
        and v["state"] in ("WAITING", "READY")
        and not (task in s["updates"] and s["current"].get(c["target"]) != task),
        "not assignable",
    )
    hold = s["holds"].get(task)
    if hold:
        require(
            hold["actor"] == actor
            and hold["grant"] == grant
            and hold["reservation"] == string(req, "reservation"),
            "reservation mismatch",
        )
    if op == "reserve":
        require(
            not any(m["reason"] in ("sync_required", "reconcile_owner") for m in v["missing"]),
            "reconcile first",
        )
        require(c["resources"] and not hold, "no free reservation to take")
        lock(db, s, task, actor, "preflight")
        s["holds"][task] = dict(actor=actor, grant=grant, reservation=req["event"])
        return dict(reserved=task, reservation=req["event"])
    require(not v["missing"] and not v["deferred"], encoded(v["missing"]))
    require(v["context"] == string(req, "context"), "inputs or context changed")
    if any(r["phase"] == "preflight" for r in c["resources"]):
        require(hold, "reserve resources before observing")
    if c["branch_from"]:
        require(
            string(req, "base") == v["inputs"][c["branch_from"] + ".verified_commit"]["value"],
            "wrong branch base",
        )
    unlock(db, s, task)
    active = dict(
        actor=actor,
        coordinator=coord,
        grant=grant,
        task=task,
        attempt=req["event"],
        generation=s["generation"],
        reservation=hold["reservation"] if hold else None,
        context=v["context"],
        inputs=v["inputs"],
        proof=req.get("proof", {}),
        base=string(req, "base"),
        workspace=string(req, "workspace"),
        environment=string(req, "environment"),
        reconciliation=string(req, "reconciliation"),
        state="IN_PROGRESS",
        round=1 + len(s["corrections"].get(c.get("target", task), [])),
    )
    check_workspace(db, active["workspace"])
    # A transfer may preserve the previous worker's contribution.
    contributors = s.setdefault("contributors", {}).setdefault(c.get("target", task), [])
    if actor not in contributors:
        contributors.append(actor)
    s["attempts"][task] = active
    return dict(attempt=req["event"], card=v["card"], inputs=v["inputs"])


def execute(db, s, op, req):
    """Apply one operation to an isolated state under the SQLite transaction."""
    if op in ("offer", "decide"):
        return decision(s, op, req)
    if op == "status":
        return status(db, s, req)
    actor = req["actor"]
    task = req.get("task")
    if op in ("challenge", "confirm", "clear"):
        return objections(s, op, req)
    require(s["plan"], "accept a plan first")
    if task is not None:
        require(task in s["cards"], "unknown task")
    if op in ("release", "free"):
        string(req, "reconciliation")
        if op == "release":
            run = s["attempts"][task]
            require(run["attempt"] == string(req, "attempt"), "wrong attempt")
            if actor != run["actor"]:
                string(req, "handover")
            del s["attempts"][task]
        else:
            require(task not in s["attempts"] and task in s["holds"], "no preflight reservation")
            hold = s["holds"][task]
            require(
                hold["reservation"] == string(req, "reservation")
                and hold["grant"] == string(req, "grant"),
                "obsolete reservation",
            )
            if hold["actor"] != actor:
                string(req, "handover")
        unlock(db, s, task)
        return dict(released=task)
    if op == "withdraw":
        grant = string(req, "grant")
        string(req, "reason")
        del s["grants"][grant]
        for run in s["attempts"].values():
            if run["grant"] == grant:
                run["interrupted"] = req["event"]
        return dict(withdrawn=grant)
    require(not s["pending"], "pending replacement decision")
    require(load_bundle(Path(s["root"]))["digest"] == s["digest"], "accepted files changed")
    if op == "sync":
        return dict(updates=list(s["updates"]))
    if op == "grant":
        scope = req.get("scope")
        require(
            scope == "*"
            or (
                isinstance(scope, list)
                and scope
                and len(scope) == len(set(scope))
                and all(k in s["cards"] for k in scope)
            ),
            "invalid scope",
        )
        require(string(req, "digest") == s["digest"], "wrong plan")
        s["grants"][req["event"]] = dict(
            scope=scope,
            actor=actor,
            request=string(req, "request"),
            conversation=string(req, "conversation"),
        )
        return dict(grant=req["event"], scope=scope)
    if op == "recheck":
        require(s["stale"].get(task) == "recheck", "not awaiting reinstatement")
        require(not inputs_for(s, task)[1], "dependencies still missing")
        require(not any(t == task for t, k in output_taints(s)), "still disputed")
        grant = string(req, "grant")
        result = s["results"][task]
        require(
            allowed(s, grant, task) or allowed(s, grant, result["producer"]),
            "outside current assignment",
        )
        require_independent(s, result["attempt"], actor, s["grants"][grant]["actor"])
        require(
            actor not in s.get("contributors", {}).get(task, []), "independent checker required"
        )
        s["results"][task]["reinstated"] = string(req, "evidence")
        s["results"][task].update(generation=req["event"], epochs={})
        del s["stale"][task]
        return dict(reinstated=task)
    grant = string(req, "grant")
    if op == "finish":
        require(
            not any(h["grant"] == grant for h in s["holds"].values()), "reservations outstanding"
        )
        auth = s["grants"][grant]
        require(auth["actor"] == actor, "only grant coordinator may finish")
        scope = s["order"] if auth["scope"] == "*" else auth["scope"]
        require(not any(a["grant"] == grant for a in s["attempts"].values()), "work outstanding")
        for t in scope:
            logical = s["cards"][t].get("target", t)
            require(
                view(s, t, req, owner_locks(db))["state"] == "VERIFIED"
                and logical not in s["current"]
                and logical not in s["attempts"]
                and logical not in s["reopen"],
                f"not current {t}",
            )
        require(
            string(req, "delivery_context") == delivery_context(s, grant),
            "delivery_context changed, repeat combined checks",
        )
        string(req, "combined_evidence")
        string(req, "recheck")
        s["grants_finished"][grant] = s["grants"].pop(grant)
        return dict(delivered=scope, generation=s["generation"], human_acceptance=False)
    require(allowed(s, grant, task), "outside current assignment")
    require(not projection_error(s, task), "missing or mismatched update card, reconcile and sync")
    if op == "block":
        logical = s["cards"][task].get("target", task)
        current = s["current"].get(logical, logical)
        require(current == task, f"cannot block superseded work, check authority for {current}")
        require(
            task not in s["results"] or task in s["reopen"], "use challenge for a verified output"
        )
        if task in s["attempts"]:
            require(s["attempts"][task]["attempt"] == string(req, "attempt"), "wrong attempt")
            s["attempts"][task]["interrupted"] = req["event"]
        blocks = s["blocked"].setdefault(task, {})
        blocks[req["event"]] = dict(reason=string(req, "reason"), resume=string(req, "condition"))
        return dict(blocked=task, block_id=req["event"])
    if op == "reopen":
        require(
            task not in s["attempts"] and task not in s["current"],
            "reconcile owner or update first",
        )
        reason = string(req, "reason")
        blocks = s["blocked"].get(task)
        if blocks:
            if "block_id" in req:
                key = string(req, "block_id")
            else:
                require(len(blocks) == 1, "specify block_id to resolve one obstacle")
                key = next(iter(blocks))
            require(key in blocks, "unknown or already resolved block_id")
            del blocks[key]
            if blocks:
                return dict(blocked=task, resolved=key, remaining=sorted(blocks))
            del s["blocked"][task]
        else:
            require("block_id" not in req, "unknown or already resolved block_id")
            require(task in s["results"], "no block or previous result")
        if task in s["results"]:
            s["reopen"][task] = reason
        return dict(reopened=task)
    locks = owner_locks(db)
    if op in ("reserve", "claim"):
        return assign(db, s, op, req, locks)
    return advance(db, s, op, req, locks)


def advance(db, s, op, req, locks):
    task, actor = req["task"], req["actor"]
    c = s["cards"][task]
    run = check_run(s, task, req, locks)
    if op == "enter":
        phase = string(req, "phase")
        require(
            not run.get("phase") and phase != "preflight",
            "finish current phase or use reserve before claim",
        )
        lock(db, s, task, actor, phase)
        run.update(phase=phase, lease=req["event"])
        return dict(phase=phase, lease=req["event"])
    if op == "leave":
        require(string(req, "lease") == run.get("lease"), "wrong phase lease")
        string(req, "record")
        unlock(db, s, task)
        phase = run.pop("phase")
        run.pop("lease")
        run.setdefault("completed_phases", {})[phase] = req["record"]
        return dict(released=phase)
    if op == "resume":
        return dict(attempt=run["attempt"], state=run["state"], inputs=run["inputs"])
    if op == "submit":
        require(run["state"] == "IN_PROGRESS", "not in progress")
        outputs = req["outputs"]
        require(isinstance(outputs, dict) and set(outputs) == set(c["outputs"]), "wrong outputs")
        for key in outputs:
            string(outputs, key)
        run.update(
            state="IN_REVIEW",
            version=string(req, "version"),
            outputs=outputs,
            self_review=string(req, "self_review"),
            submission=req["event"],
        )
        return dict(submission=req["event"], round=run["round"])
    require(
        run["state"] == "IN_REVIEW" and run["submission"] == string(req, "submission"),
        "wrong submitted revision",
    )
    if op == "revise":
        string(req, "findings")
        require(not run.get("phase"), "finish active phase before revising")
        run.pop("completed_phases", None)
        s["corrections"].setdefault(c.get("target", task), []).append(req["event"])
        run.update(state="IN_PROGRESS", round=run["round"] + 1)
        return dict(round=run["round"])
    require(op == "verify", "unknown operation")
    require(not run.get("phase"), "finish active phase first")
    require(
        all(
            r["phase"] == "preflight" or r["phase"] in run.get("completed_phases", {})
            for r in c["resources"]
        ),
        "required shared phase missing",
    )
    participants = validated_reviews(s, req, run)
    logical = c.get("target", task)
    for event, case in s["challenges"].items():
        if case["task"] == logical and case["state"] != "cleared":
            require(
                run["outputs"].get(case["output"]) != case["value"],
                f"unresolved challenge {event} for this content",
            )
            # A post-delivery objection can trigger a repair without "revise".
            # Check only findings on the current publication, including repairs via U.
            if (
                s["results"].get(logical, {}).get("outputs", {}).get(case["output"])
                == case["value"]
            ):
                string(req, "prior_check")
    old = s["results"].get(logical)
    previous_taints = output_taints(s) if old else {}
    if old:
        string(req, "change")
    result = dict(
        author=actor,
        producer=task,
        attempt=run["attempt"],
        version=run["version"],
        outputs=run["outputs"],
        report=req["report"],
        base=run["base"],
        generation=req["event"],
    )
    s["publications"][run["attempt"]] = dict(logical=logical, participants=participants, **result)
    s["results"][logical] = result
    s["corrections"].pop(logical, None)
    del s["attempts"][task]
    s["stale"].pop(logical, None)
    s["current"].pop(logical, None)
    s["blocked"].pop(logical, None)
    s["reopen"].pop(logical, None)
    unlock(db, s, task)
    updated = (
        pending_updates(s, logical, req["change"], req.get("unaffected", {}), previous_taints)
        if old
        else []
    )
    return dict(verified=logical, producer=task, result=result, updates=updated)


def connect(path):
    require(not path.is_symlink(), "database must be a regular local file")
    db = sqlite3.connect(path, timeout=10, isolation_level=None)
    names = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not names.issubset({"topics", "events", "locks", "revisions"}):
        db.close()
        raise ValueError("unrelated database")
    db.executescript(
        """
    CREATE TABLE IF NOT EXISTS topics(topic TEXT PRIMARY KEY, rev INTEGER, data TEXT);
    CREATE TABLE IF NOT EXISTS events(topic TEXT, event TEXT, rev INTEGER, op TEXT,
       payload TEXT, result TEXT, created TEXT, PRIMARY KEY(topic,event), UNIQUE(topic,rev));
    CREATE TABLE IF NOT EXISTS locks(name TEXT PRIMARY KEY, topic TEXT, task TEXT, actor TEXT);
    CREATE TABLE IF NOT EXISTS revisions(topic TEXT, task TEXT, revision INTEGER, plan TEXT,
        content TEXT, hash TEXT, PRIMARY KEY(topic,task,revision,plan));
    """
    )
    return db


def transact(path, topic, op, req):
    require(op in ACTIONS and isinstance(req, dict), "unknown operation or non-object payload")
    require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}", topic), "invalid topic")
    if op == "inspect":
        root, bundle = snapshot(req)
        graph = {t: card["depends_on"] for t, card in bundle.get("cards", {}).items()}
        return dict(
            root=str(root), graph=graph, **{k: v for k, v in bundle.items() if k != "cards"}
        )
    if op == "status" and not path.exists():
        return dict(rev=0, topic=topic, unregistered=True)
    require(path.is_file() or op == "offer", "no shared journal, check path")
    db = connect(path)
    try:
        db.execute("BEGIN IMMEDIATE" if op not in READS else "BEGIN")
        row = db.execute("SELECT rev,data FROM topics WHERE topic=?", (topic,)).fetchone()
        rev, s = (row[0], json.loads(row[1])) if row else (0, dict(fresh(), topic=topic))
        # A topic written by the earlier release stored just one outstanding reason.
        for task, blocks in s["blocked"].items():
            if isinstance(blocks.get("reason"), str):
                s["blocked"][task] = {"legacy:" + task: blocks}
        if op == "card":
            key = (topic, string(req, "task"), req["revision"], string(req, "plan"))
            saved = db.execute(
                "SELECT content,hash FROM revisions WHERE topic=? AND task=? AND revision=? AND plan=?",
                key,
            ).fetchone()
            require(
                saved and saved[1] == sha(saved[0].encode()), "unknown or damaged historical card"
            )
            return dict(rev=rev, text=saved[0], digest=saved[1])
        if op == "history":
            events = []
            for event, idx, action, raw, result, created in db.execute(
                "SELECT event,rev,op,payload,result,created FROM events WHERE topic=? AND rev>? ORDER BY rev",
                (topic, int(req.get("after", 0))),
            ):
                payload = json.loads(raw)
                if "task" in req and payload.get("task") != req["task"]:
                    continue
                events.append(
                    dict(
                        event=event,
                        rev=idx,
                        op=action,
                        payload=payload,
                        result=json.loads(result),
                        created=created,
                    )
                )
                if len(events) >= 50:
                    break
            return dict(rev=rev, events=events)
        if op == "status":
            return dict(rev=rev, unregistered=not bool(row), **execute(db, s, op, req))
        event = string(req, "event")
        string(req, "actor")
        retry = db.execute(
            "SELECT op,payload,result FROM events WHERE topic=? AND event=?", (topic, event)
        ).fetchone()
        if retry:
            require(retry[:2] == (op, encoded(req)), "event conflict")
            return dict(json.loads(retry[2]), replay=True, current_rev=rev)
        require(
            type(req.get("rev")) is int and req["rev"] == rev,
            f"revision conflict, read status at {rev}",
        )
        require(row or op == "offer", "unknown topic")
        result = dict(rev=rev + 1, **execute(db, s, op, req))
        save = (
            s.get("order", [])
            if op == "decide" and req["accept"]
            else (result.get("updates", []) if op == "verify" else [])
        )
        for task in save:
            card = s["cards"][task]
            db.execute(
                "INSERT INTO revisions VALUES(?,?,?,?,?,?)",
                (topic, task, card["revision"], s["plan"], card["text"], card["hash"]),
            )
        db.execute("INSERT OR REPLACE INTO topics VALUES(?,?,?)", (topic, rev + 1, encoded(s)))
        db.execute(
            "INSERT INTO events VALUES(?,?,?,?,?,?,?)",
            (topic, event, rev + 1, op, encoded(req), encoded(result), now()),
        )
        db.commit()
        # Projection cannot be atomic with SQLite. The DB owns the bytes and issuance
        # fails closed on missing cards. Re-read under a write lock before projecting.
        if op == "sync" or result.get("updates"):
            try:
                db.execute("BEGIN IMMEDIATE")
                active = json.loads(
                    db.execute("SELECT data FROM topics WHERE topic=?", (topic,)).fetchone()[0]
                )
                sync_updates(active)
                db.commit()
            except (OSError, ValueError, sqlite3.Error) as exc:
                result["committed_sync_required"] = str(exc)
        return result
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("topic")
    parser.add_argument("operation", choices=sorted(ACTIONS))
    parser.add_argument("payload", nargs="?", default="{}", help="JSON object, or - for stdin")
    args = parser.parse_args()
    try:
        req = json.loads(
            sys.stdin.read() if args.payload == "-" else args.payload, object_pairs_hook=unique
        )
        print(encoded(transact(args.database, args.topic, args.operation, req)))
    except (
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        OSError,
        sqlite3.Error,
        OverflowError,
    ) as err:
        print(encoded(dict(error=str(err))))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
