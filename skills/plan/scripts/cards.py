"""Read the immutable Markdown plan. Execution state and tasks/updates are separate."""

import os
import re
import stat
from contextlib import ExitStack
from graphlib import CycleError, TopologicalSorter
from hashlib import sha256
from pathlib import Path

import yaml


_ID = re.compile(r"[a-zA-Z][a-zA-Z0-9_-]{0,63}")
_HEADER = re.compile(r"---[ \t]*\r?\n(.*?)^---[ \t]*\r?\n", re.M | re.S)


class _CardLoader(yaml.SafeLoader):
    """Keep YAML keys unambiguous, including inside depends_on and list items."""

    def compose_node(self, parent, index):
        event = self.peek_event()
        if event.anchor is not None or event.tag is not None:
            raise ValueError("unsupported YAML anchor, alias or explicit tag")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key, _ in node.value:
            if key.tag != "tag:yaml.org,2002:str" or key.value in seen:
                raise ValueError(f"non-string or duplicate YAML key {key.value!r}")
            seen.add(key.value)
        return super().construct_mapping(node, deep)


def _fields(value, names, context):
    if not isinstance(value, dict):
        raise ValueError(f"{context} must be a mapping")
    diff = set(names.split()) ^ value.keys()
    if diff:
        raise ValueError(f"{context} has missing or unknown fields {sorted(diff)}")


def _identifier(value, context):
    if not isinstance(value, str) or not _ID.fullmatch(value):
        raise ValueError(f"invalid {context} ID {value!r}")


def _outputs(value, context):
    if not isinstance(value, list) or not value:
        raise ValueError(f"{context} must be a nonempty output list")
    for name in value:
        _identifier(name, context)
    if len(set(value)) != len(value):
        raise ValueError(f"{context} has duplicate output names")


def _entries(card, name, fields):
    if not isinstance(card[name], list):
        raise ValueError(f"{name} must be a list")
    seen = set()
    for entry in card[name]:
        _fields(entry, fields, name)
        for key, value in entry.items():
            if not isinstance(value, str) or not value.strip() or "\0" in value:
                raise ValueError(f"{name}.{key} must be a nonempty string")
            value.encode("utf-8")  # YAML escapes can introduce unpaired surrogates.
        _identifier(entry["id"], name)
        key = (entry["id"], entry.get("phase"))
        if key in seen:
            raise ValueError(f"duplicate {name} entry {key}")
        seen.add(key)
    return card[name]


def _card(text, task):
    header = _HEADER.match(text)
    if not header or not text[header.end() :].strip():
        raise ValueError("expected YAML header delimited by --- and a card body")
    card = yaml.load(header[1], Loader=_CardLoader)
    _fields(
        card,
        "id plan revision kind depends_on outputs branch_from "
        "external_inputs preflight_checks resources",
        "card",
    )
    if card["id"] != task or re.fullmatch(r"U[0-9]+", task):
        raise ValueError("id must match the filename and exclude reserved update IDs")
    _identifier(card["plan"], "plan")
    if type(card["revision"]) is not int or card["revision"] < 1:
        raise ValueError("revision must be a positive integer")
    if card["kind"] not in ("task", "integration", "research"):
        raise ValueError("kind must be task, integration or research")
    _outputs(card["outputs"], "outputs")
    deps = card["depends_on"]
    if not isinstance(deps, dict):
        raise ValueError("depends_on must be a mapping")
    inputs = set()
    for source, outputs in deps.items():
        _identifier(source, "depends_on")
        _outputs(outputs, f"depends_on.{source}")
        inputs.update(f"{source}.{out}" for out in outputs)
    source = card["branch_from"]
    if source is not None:
        _identifier(source, "branch_from")
        if "verified_commit" not in deps.get(source, []):
            raise ValueError(f"branch_from requires {source}.verified_commit in depends_on")
    for item in _entries(card, "external_inputs", "id source version evidence"):
        inputs.add(item["id"])
    for check in _entries(card, "preflight_checks", "id input applies_to evidence"):
        if check["id"] in inputs:
            raise ValueError(f"ambiguous proof ID {check['id']}")
        if check["input"] not in inputs:
            raise ValueError(f"unknown preflight_checks input {check['input']}")
    for resource in _entries(card, "resources", "id access phase"):
        _identifier(resource["phase"], "resources.phase")
        if resource["access"] != "exclusive":
            raise ValueError("resources.access must be exclusive")
    return card


def _order(cards):
    for task, card in cards.items():
        for source, outputs in card["depends_on"].items():
            if source not in cards:
                raise ValueError(f"{task} has unknown dependency {source}")
            missing = set(outputs) - set(cards[source]["outputs"])
            if missing:
                raise ValueError(
                    f"{task} requires undeclared outputs {sorted(missing)} of {source}"
                )
    graph = TopologicalSorter({t: sorted(c["depends_on"]) for t, c in cards.items()})
    try:
        return list(graph.static_order())
    except CycleError as exc:
        raise ValueError(f"dependency cycle {' -> '.join(exc.args[1])}") from exc


def _read_files(root):
    # Pin directories and open each file relative to its parent without following links.
    with ExitStack() as stack:
        flags = os.O_RDONLY | os.O_NOFOLLOW
        base = os.open(root, flags | os.O_DIRECTORY)
        stack.callback(os.close, base)
        missing = {"brainstorm.md", "plan.md", "tasks"} - set(os.listdir(base))
        if missing:
            raise ValueError(f"missing bundle paths {sorted(missing)}")
        tasks = os.open("tasks", flags | os.O_DIRECTORY, dir_fd=base)
        stack.callback(os.close, tasks)
        files = {"brainstorm.md": base, "plan.md": base}
        names = set()
        for name in sorted(os.listdir(tasks)):
            if not name.lower().endswith(".md"):
                continue
            _identifier(name[:-3], "tasks")
            if not name.endswith(".md") or name.lower() in names:
                raise ValueError(f"ambiguous card path tasks/{name}")
            names.add(name.lower())
            files[f"tasks/{name}"] = tasks
        for path, directory in files.items():
            fd = os.open(Path(path).name, flags | os.O_NONBLOCK, dir_fd=directory)
            with os.fdopen(fd, "rb") as stream:
                if not stat.S_ISREG(os.fstat(fd).st_mode):
                    raise ValueError(f"{path} must be a regular file")
                yield path, stream.read()


def load_bundle(root: Path) -> dict:
    """Hash sorted relative paths with NUL, uint64 big-endian size and raw bytes."""
    digest = sha256()
    files = {}
    cards = {}
    plan = None
    path = str(root)
    try:
        for path, raw in _read_files(root):
            text = raw.decode("utf-8")
            if not text.strip() or "\0" in text:
                raise ValueError("expected nonempty UTF-8 text without NUL")
            files[path] = sha256(raw).hexdigest()
            digest.update(path.encode("utf-8") + b"\0" + len(raw).to_bytes(8, "big"))
            digest.update(raw)
            if path.startswith("tasks/"):
                task = Path(path).stem
                card = _card(text, task)
                if plan is not None and plan != card["plan"]:
                    raise ValueError(f"expected plan {plan}")
                plan = card["plan"]
                cards[task] = dict(card, hash=files[path], text=text)
    except OSError as exc:
        raise ValueError(f"{root} — {exc}") from exc
    except (yaml.YAMLError, ValueError, RecursionError, OverflowError) as exc:
        raise ValueError(f"{path} — {exc}") from exc
    if not cards:
        raise ValueError("expected at least one original card in tasks/<ID>.md")
    return dict(
        brief=files["brainstorm.md"],
        digest=digest.hexdigest(),
        files=files,
        plan=plan,
        cards=cards,
        order=_order(cards),
    )
