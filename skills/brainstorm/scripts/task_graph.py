"""Plan eligibility, evidence bindings and deterministic update-card projections."""

import hashlib
import json
import os
from pathlib import Path
import tempfile

import yaml


def require(ok, message):
    if not ok:
        raise ValueError(message)


def string(obj, key):
    value = obj.get(key)
    require(isinstance(value, str) and value.strip(), f"expected nonempty {key}")
    return value


def encoded(value):
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    )


def sha(data):
    return hashlib.sha256(data).hexdigest()


def stamp(value):
    return sha(encoded(value).encode())


def output_taints(s):
    """Output-granular at the source. Downstream outputs depend on all declared inputs."""
    taints = {}
    for event, case in s["challenges"].items():
        result = s["results"].get(case["task"], {})
        if (
            case["state"] != "cleared"
            and result.get("outputs", {}).get(case["output"]) == case["value"]
        ):
            taints.setdefault((case["task"], case["output"]), set()).add(event)
    for task in s.get("order", []):
        causes = set()
        for parent, keys in s["cards"][task]["depends_on"].items():
            for key in keys:
                causes.update(taints.get((parent, key), ()))
        if causes:
            for key in s["cards"][task]["outputs"]:
                taints.setdefault((task, key), set()).update(causes)
    return taints


def update_path(s, task):
    return Path(s["root"]) / "tasks" / "updates" / (task + ".md")


def update_text(card):
    fields = {k: v for k, v in card.items() if k not in ("text", "hash", "body")}
    return (
        "---\n"
        + yaml.safe_dump(fields, sort_keys=False, allow_unicode=True)
        + "---\n\n"
        + card["body"]
    )


def sync_updates(s):
    """Rebuild missing or known older projections only. Never clobber unrelated files."""
    conflicts = []
    for task, data in s["updates"].items():
        try:
            sync_update(s, task, data)
        except (OSError, ValueError) as error:
            conflicts.append(f"{task}: {error}")
    require(not conflicts, " | ".join(conflicts))


def sync_update(s, task, data):
    path = update_path(s, task)
    require(not path.parent.is_symlink() and not path.is_symlink(), "unsafe update path")
    path.parent.mkdir(exist_ok=True)
    if path.exists():
        require(path.is_file(), f"expected regular file at {path}")
        digest = sha(path.read_bytes())
        if digest == s["cards"][task]["hash"]:
            return
        require(
            digest in data["prior"],
            f"foreign edit at {path}, preserve and reconcile before sync",
        )
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temp.write(s["cards"][task]["text"].encode())
        temp.flush()
        os.fsync(temp.fileno())
    os.replace(temp.name, path)


def projection_error(s, task):
    if task not in s["updates"]:
        return []
    p = update_path(s, task)
    if (
        p.parent.is_symlink()
        or p.is_symlink()
        or not p.is_file()
        or sha(p.read_bytes()) != s["cards"][task]["hash"]
    ):
        return [dict(reason="sync_required", task=task, path=str(p))]
    return []


def producer_errors(s, task):
    # Check every actual producer on this path, including aliases behind a logical T.
    seen, errors = set(), []
    stack = [task]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        result = s["results"].get(node)
        if result:
            errors.extend(projection_error(s, result["producer"]))
        stack.extend(s["cards"][node]["depends_on"])
    return errors


def output_ref(s, task, key):
    r = s["results"].get(task)
    if not r:
        return None
    return dict(
        task=task,
        output=key,
        producer=r["producer"],
        attempt=r["attempt"],
        version=r["version"],
        value=r["outputs"][key],
        report=r["report"],
        generation=r.get("epochs", {}).get(key, r["generation"]),
    )


def dependency_details(s, task, logical, key, taints):
    """Trace one path per blocker without enumerating every route in a diamond."""
    # The accepted graph uses logical IDs. Restrict each step to the
    # disputed outputs or pending prerequisites of the requested edge.
    paths = {logical: [logical, task]}
    # Different outputs of the same ancestor can reach us by disjoint routes.
    routes = {logical: {event: paths[logical] for event in taints.get((logical, key), ())}}
    for node in reversed(s["order"]):
        if node not in paths:
            continue
        for parent, keys in s["cards"][node]["depends_on"].items():
            issues = set().union(*(taints.get((parent, k), ()) for k in keys))
            if issues or parent in s["stale"] or parent not in s["results"]:
                paths.setdefault(parent, [parent, *paths[node]])
                parent_routes = routes.setdefault(parent, {})
                for event in issues:
                    parent_routes.setdefault(event, [parent, *routes[node][event]])
    resume, witnesses = [], []
    for node in s["order"]:
        if node not in paths:
            continue
        actions = []
        for event, path in sorted(routes[node].items()):
            issue = s["challenges"][event]
            if issue["task"] == node:
                actions.append(
                    dict(
                        action="resolve",
                        task=node,
                        challenge=event,
                        output=issue["output"],
                        path=path,
                    )
                )
        if s["stale"].get(node) == "recheck" and not s["reopen"].get(node):
            actions.append(dict(action="recheck", task=node))
        elif node in s["current"] or node not in s["results"] or node in s["stale"]:
            actions.append(dict(action="verify", task=s["current"].get(node, node)))
        for action in actions:
            path = action.setdefault("path", paths[node])
            if path not in witnesses:
                witnesses.append(path)
            resume.append(action)
    if not resume:
        witnesses.append(paths[logical])
        resume.append(dict(action="reconcile", task=task))
    return dict(paths=witnesses, resume=resume)


def inputs_for(s, task):
    """U dependencies identify actual work. Resolve to the logical T for verification."""
    inputs, missing = {}, []
    taints = output_taints(s)
    for parent, keys in s["cards"][task]["depends_on"].items():
        logical = s["cards"][parent].get("target", parent)
        missing.extend(producer_errors(s, logical))
        for key in keys:
            ref = output_ref(s, logical, key)
            issues = sorted(taints.get((logical, key), ()))
            required = s["current"].get(logical, parent)
            if (
                issues
                or not ref
                or logical in s["stale"]
                or (parent != logical and ref["producer"] != parent)
            ):
                missing.append(
                    dict(
                        task=required,
                        requires=key,
                        logical=logical,
                        reason="disputed" if issues else "awaiting_verification",
                        challenges=issues,
                        **dependency_details(s, task, logical, key, taints),
                    )
                )
            else:
                inputs[f"{parent}.{key}"] = ref
    return inputs, missing


def pending_updates(s, source, reason, unaffected, previous_taints):
    """One new or revised U per already verified affected output, topological order."""
    require(isinstance(unaffected, dict), "expected an exemption mapping")
    changed = {source}
    touched = []
    # A replacement may retire a dispute without a clear event. Track the
    # published consumers whose guarantees have just lost their last taint.
    restored = {
        task
        for task, _ in previous_taints.keys() - output_taints(s).keys()
        if task != source and task in s["results"]
    }
    for task in s["order"]:
        original = s["cards"][task]
        parents = original["depends_on"]
        if not changed.intersection(parents):
            continue
        if task in unaffected:
            require(
                task in s["results"] and task not in s["stale"] and task not in s["attempts"],
                "exemption needs a current, independently verified result",
            )
            inputs, missing = inputs_for(s, task)
            require(not missing, "cannot exempt a missing or disputed input")
            result = s["results"][task]
            result["equivalence"] = dict(reason=string(unaffected, task), inputs=inputs)
            if task in restored:
                # The bytes may be reusable, but pre-dispute observations
                # cannot establish eligibility under the new evidence.
                result.update(generation=s["results"][source]["generation"], epochs={})
            continue
        changed.add(task)
        if task in s["attempts"]:
            s["attempts"][task]["interrupted"] = reason
        previous = s["results"].get(task)
        if not previous:
            continue
        u = s["current"].get(task)
        if not u:
            u = f"U{s['next_update']:03d}"
            s["next_update"] += 1
            s["current"][task] = u
            s["updates"][u] = dict(prior=[], causes=[])
        record = s["updates"][u]
        if u in s["cards"]:
            record["prior"].append(s["cards"][u]["hash"])
        if u in s["attempts"]:
            s["attempts"][u]["interrupted"] = reason
        s["stale"][task] = u
        if task in s["blocked"]:
            s["blocked"][u] = s["blocked"].pop(task)
        mapping = {
            parent: s["current"].get(parent, s["results"][parent]["producer"]) for parent in parents
        }
        c = {k: v for k, v in original.items() if k not in ("text", "hash")}
        c.update(
            id=u,
            kind="update",
            target=task,
            revision=len(record["prior"]) + 1,
            depends_on={mapping[p]: labels for p, labels in parents.items()},
            branch_from=mapping.get(original["branch_from"]),
        )
        c["preflight_checks"] = []
        for check in original["preflight_checks"]:
            first, dot, rest = check["input"].partition(".")
            c["preflight_checks"].append(
                dict(check, input=mapping[first] + "." + rest if dot else first)
            )
        # A historical artifact is a comparison baseline. Requiring a
        # current verification of the target would create a self-dependency.
        occupied = {item["id"] for _, item in needs(c)}
        baseline = "prior_result"
        suffix = 1
        while baseline in occupied:
            suffix += 1
            baseline = f"prior_result_{suffix}"
        c["external_inputs"] = [
            *original["external_inputs"],
            dict(
                id=baseline,
                source=f"journal/{s['plan']}/{previous['producer']}/{previous['attempt']}",
                version=previous["version"],
                evidence="checked_previous_result_and_base",
            ),
        ]
        if previous["producer"] != task:
            c["previous_update"] = previous["producer"]
        c["inputs"] = {
            mapping[p]: ("pending" if p in s["current"] else s["results"][p]["version"])
            for p in parents
        }
        record["causes"].append(
            dict(
                source=source,
                version=s["results"][source]["version"],
                attempt=s["results"][source]["attempt"],
                reason=reason,
            )
        )
        c["trigger"] = record["causes"][-1]
        # Keep prose in the author's language. The original task supplies
        # obligations and the replacing author supplies the new instructions.
        c["body"] = (
            f"# {u} → {task}\n\n[brainstorm.md](../../brainstorm.md) · [plan.md](../../plan.md) · "
            f"[{task}.md](../{task}.md)\n\n"
            f"    {encoded(dict(previous_result=previous))}\n\n"
            f"    {encoded(dict(changes=record['causes']))}\n"
        )
        c["text"] = update_text(c)
        c["hash"] = sha(c["text"].encode())
        s["cards"][u] = c
        touched.append(u)
    # Equivalence covers only the named result. As after clear, other
    # previously disputed consumers need their own evidence in graph order.
    for task in restored - unaffected.keys() - s["current"].keys():
        s["stale"][task] = "recheck"
    require(
        set(unaffected).issubset(
            {t for t in s["order"] if set(s["cards"][t]["depends_on"]) & changed}
        ),
        "unknown exemption",
    )
    return touched


def allowed(s, grant, task):
    scope = s["grants"].get(grant, {}).get("scope", [])
    return scope == "*" or task in scope


def needs(c):
    return [("external", x) for x in c["external_inputs"]] + [
        ("check", x) for x in c["preflight_checks"]
    ]


def observations(c, req, context):
    proof = req.get("proof", {})
    require(isinstance(proof, dict), "proof must be an object")
    missing = []
    names = {x["id"] for _, x in needs(c)}
    require(set(proof) <= names, "unknown proof ID")
    for kind, x in needs(c):
        item = proof.get(x["id"])
        if x["id"] not in proof:
            invalid = ["missing"]
        elif not isinstance(item, dict):
            invalid = ["object"]
        else:
            invalid = [] if item.get("passed") is True else ["passed"]
            expected = dict(context=context, evidence=x["evidence"])
            if kind == "external":
                expected["version"] = x["version"]
            invalid.extend(k for k, v in expected.items() if item.get(k) != v)
            invalid.extend(
                k
                for k in ("method", "observer", "date", "observed", "record")
                if not isinstance(item.get(k), str) or not item[k].strip()
            )
        if invalid:
            missing.append(dict(reason=kind, invalid=invalid, **x))
    return missing


def view(s, task, req, locks):
    c = s["cards"][task]
    logical = c.get("target", task)
    run = s["attempts"].get(task)
    result = s["results"].get(logical)
    current = s["current"].get(logical)
    # A published update names the same result as its logical task. Its frozen card
    # retains the original inputs, while eligibility follows the current graph.
    published = result and task == result["producer"] and task != current
    inputs, missing = inputs_for(s, logical if published else task)
    deferred = []
    missing.extend(projection_error(s, task))
    if s["pending"]:
        missing.append(dict(reason="pending_decision"))
    if current and current != task:
        missing.append(dict(reason="superseded", task=current))
    completed = bool(result and (task == logical or task == result["producer"]))
    if task in s["updates"] and current != task and not completed:
        missing.append(dict(reason="historical_update"))
    if s["stale"].get(logical) == "recheck" and not s["reopen"].get(logical):
        missing.append(
            dict(reason="recheck", task=logical, requires="independent evidence of applicability")
        )
    if task != logical and (logical in s["attempts"] or logical in s["holds"]):
        missing.append(dict(reason="reconcile_owner", task=logical))
    if completed and task == logical and result["producer"] != task:
        missing.extend(projection_error(s, result["producer"]))
    for key, detail in sorted(s["blocked"].get(task, {}).items()):
        missing.append(dict(reason="blocked", block_id=key, detail=detail))
    if run and run.get("interrupted"):
        missing.append(dict(reason="interrupted", detail=run["interrupted"]))
    settled = completed and not run and task not in s.get("reopen", {})
    for resource in [] if settled else c["resources"]:
        if resource["phase"] != (run.get("phase") if run else "preflight"):
            continue
        lock = locks.get(resource["id"])
        if lock and (lock["topic"], lock["task"], lock["actor"]) != (
            s["topic"],
            task,
            req.get("actor"),
        ):
            missing.append(dict(reason="resource", resource=resource["id"], held_by=lock))
    context = stamp(
        [
            s["digest"],
            s["generation"],
            c["hash"],
            inputs,
            req.get("environment"),
            req.get("base"),
            req.get("workspace"),
            req.get("actor"),
            req.get("grant"),
            run.get("reservation") if run else s["holds"].get(task, {}).get("reservation"),
        ]
    )
    if task != logical and result:
        # The target is a publication guard, not an input. An update must
        # still be able to repair a disputed target using its actual inputs.
        context = stamp(
            [context, result["attempt"], result["generation"], result.get("epochs", {})]
        )
    for item in (
        [] if settled else observations(c, run or req, context if not run else run["context"])
    ):
        parent = item.get("input", "").partition(".")[0]
        if parent in c["depends_on"] and any(
            m.get("logical") == s["cards"][parent].get("target", parent) for m in missing
        ):
            deferred.append(item)
        else:
            missing.append(item)
    tainted = output_taints(s)
    objections = sorted(
        {issue for (t, _), issues in tainted.items() if t == logical for issue in issues}
    )
    if run:
        state = "BLOCKED" if missing else run["state"]
    elif task in s["blocked"]:
        state = "BLOCKED"
    elif completed and task not in s.get("reopen", {}):
        state = "STALE" if objections or logical in s["stale"] or missing else "VERIFIED"
    elif task in s["updates"] and current != task:
        state = "HISTORICAL"
    else:
        state = "WAITING" if missing else "READY"
    data = dict(
        id=task,
        state=state,
        revision=c["revision"],
        missing=missing,
        deferred=deferred,
        inputs=inputs,
        context=context,
        challenges=objections,
        authorized=allowed(s, req.get("grant"), task),
        card=str(
            update_path(s, task)
            if task in s["updates"]
            else Path(s["root"]) / "tasks" / (task + ".md")
        ),
    )
    if result:
        data["result"] = result
    if run:
        data["assignment"] = {k: v for k, v in run.items() if k != "proof"}
    if current and current != task:
        data["update"] = current
    return data


def stop_consumers(s, note):
    target = s["current"].get(s["challenges"][note]["task"])
    for task, run in s["attempts"].items():
        if task == target or inputs_for(s, task)[1]:
            run["interrupted"] = note


def check_run(s, task, req, locks):
    run = s["attempts"][task]
    for k in ("attempt", "actor", "grant", "environment", "base", "workspace"):
        require(string(req, k) == run[k], f"wrong {k}")
    require(allowed(s, run["grant"], task), "grant inactive")
    require(run["generation"] == s["generation"], "obsolete grant")
    v = view(s, task, req, locks)
    require(
        not v["missing"] and run["context"] == v["context"], "obsolete assignment, inspect status"
    )
    string(req, "recheck")
    return run
