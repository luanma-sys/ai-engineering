"""Prepare a reviewed project snapshot from local, trusted checkouts."""
import argparse
import difflib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import jsonschema
import yaml

from core import ROOT, child, digest, dump, read, require, route, selected, validate_schema


def revision(root):
    result = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                            capture_output=True, text=True)
    if result.returncode or Path(result.stdout.strip()).resolve() != root:
        return None
    return subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"],
                                   text=True).strip()


def starter(project, args):
    choices = []
    if args.preset in ("recommended", "standards-only"):
        choices.append("common:completion")
        if (project / "go.mod").is_file():
            choices.append("common:go")
        if (project / "tsconfig.json").is_file():
            choices.append("common:typescript")
    if args.preset == "ai-only":
        choices.append("common:explain-module")
    if args.select:
        choices = ["common:" + key for key in args.select]
    if args.preset == "custom":
        require(choices, "custom needs --select")
    return {"schema-version": 1, "storage": {"mode": args.mode},
            "agents": args.agent or ["codex"],
            "sources": [{"id": "common", "version": read(ROOT / "release.yaml")["version"],
                         "repository": "https://github.com/luanma-sys/ai-engineering.git"}],
            "modules": choices,
            "ai": {"skills-mode": "on-demand", "project-knowledge": {"enabled": False},
                   "knowledge-bases": []}}


def source_roots(args, config):
    registry = Path.home() / ".engineering" / "config.yaml"
    roots = {"common": str(ROOT)}
    if registry.is_file():
        roots.update(read(registry).get("repositories", {}))
    for binding in args.source:
        name, sep, path = binding.partition("=")
        require(sep and name and path, "Expected --source alias=directory")
        roots[name] = path
    result = {}
    for source in config["sources"]:
        name = source["id"]
        require(name in roots, f"Supply --source {name}=directory")
        path = Path(roots[name]).expanduser().resolve(strict=True)
        require(path.is_dir(), f"Missing checkout {path}")
        result[name] = path
    return result


def inventory(config, roots):
    catalogs, versions = {}, {}
    for source in config["sources"]:
        alias = source["id"]
        root = roots[alias]
        release = read(child(root, "release.yaml"))
        require(release["version"] == source["version"], f"Version mismatch for {alias}")
        versions[alias] = {"version": source["version"], "commit": revision(root)}
        catalogs[alias] = read(child(root, "catalog.yaml"), "catalog")
    scopes = selected(config, catalogs)
    files, paths = {}, {}
    for scope, entries in scopes.items():
        paths[scope] = {}
        for ref, item in entries.items():
            alias = ref.split(":")[0]
            root = roots[alias]
            path = child(root, item["path"])
            require(path.is_file(), f"Missing file: {path}")
            paths[scope][ref] = alias + "/" + item["path"]
            if item["kind"] == "skill":
                require(path.name == "SKILL.md" and path.parent != root, f"Invalid skill: {path}")
                parts = [p for p in path.parent.rglob("*") if p.is_file()]
            else:
                parts = [path]
            # Older external catalogs may still keep third-party at the root.
            components = path.relative_to(root).parts
            if "third-party" in components[:-2]:
                vendor = root.joinpath(*components[:components.index("third-party") + 2])
                parts += [vendor / "LICENSE", vendor / "source.yaml"]
            for part in parts:
                rel = part.relative_to(root).as_posix()
                files[alias + "/" + rel] = child(root, rel).read_bytes()
    lock = {"sources": versions, "scopes": paths,
            "files": {k: digest(files[k]) for k in sorted(files)}}
    return lock, files


def managed(old, body, label="ai-engineering", comment=False):
    def marker(edge):
        value = f"{label}:{edge}"
        return "# " + value if comment else "<!-- " + value + " -->"
    begin, end = marker("begin"), marker("end")
    text = old.decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    block = nl.join([begin, *body.splitlines(), end])
    if begin in text or end in text:
        require(text.count(begin) == text.count(end) == 1 and text.index(begin) < text.index(end),
                f"Ambiguous {label} markers")
        current = text[text.index(begin):text.index(end) + len(end)]
        require(current == block, "Existing managed text differs. Review it before replacing.")
        return (text[:text.index(begin)] + block + text[text.index(end) + len(end):]).encode()
    separator = nl if not text or text.endswith("\n") else nl * 2
    return ((text + separator if text else "") + block + nl).encode()


def existing(path):
    return path.read_bytes() if path.exists() else b""


def prepare(args):
    project = args.project.resolve(strict=True)
    require(project.is_dir() and project != ROOT, "Choose a separate consumer project")
    folder = args.folder
    require(all(p.lower() != ".git" for p in folder.split("/")), "Invalid folder")
    home = child(project, folder)
    settings = child(home, "config.yaml")
    lockfile = child(home, "lock.yaml")
    if args.command == "init":
        proposed = args.config or settings
        if proposed.is_file():
            config = read(proposed, "config")
            if settings.exists():
                require(config == read(settings, "config")
                        and (not args.select or config.get("modules") ==
                             ["common:" + key for key in args.select])
                        and (not args.agent or config.get("agents") == args.agent),
                        "Already initialized. Preview a change with sync --config PATH")
        else:
            require(not args.config, "Configuration file missing")
            config = starter(project, args)
    else:
        require(settings.is_file() and lockfile.is_file(), "Run init first")
        config = read(args.config or settings, "config")
    validate_schema(config, "config")
    roots = source_roots(args, config)
    for root in roots.values():
        require(not home.is_relative_to(root) and not root.is_relative_to(home),
                "Keep the source and managed directory separate")
    snapshot = config["storage"]["mode"] == "snapshot"
    old = read(lockfile) if lockfile.exists() else {}
    old_files = old.get("files", {}) if old.get("mode") == "snapshot" else {}
    lock, files = inventory(config, roots)
    lock["mode"] = config["storage"]["mode"]
    if not snapshot:
        lock["shared"] = {k: v.as_posix() for k, v in roots.items()}
    desired = {}
    attributes = child(home, ".gitattributes")
    desired[attributes] = managed(existing(attributes), "sources/** -text", comment=True)
    if not settings.exists() or args.config:
        desired[settings] = args.config.read_bytes() if args.config else dump(config)
    target = child(home, "sources")
    for key in sorted(set(old_files) | (set(files) if snapshot else set())):
        dest = child(target, key)
        if key in old_files:
            require(dest.is_file() and digest(existing(dest)) == old_files[key],
                    f"Review local snapshot change before syncing: {dest}")
        else:
            require(not dest.exists(), f"Unmanaged file: {dest}")
        desired[dest] = files.get(key) if snapshot else None

    guide = (f"Read `{folder}/config.yaml` and `{folder}/lock.yaml`. Use the lock's scopes "
             "for the changed paths, including parent scopes. "
             + (f"Resolve entries under `{folder}/sources/`. " if snapshot else
                "Resolve the first path component using the lock's shared directory map. ")
             + "Read relevant files and dependencies only. Report conflicting rules, missing "
             "sources and unverified checks. Keep project knowledge off unless enabled. "
             "Apply provider permissions before sending any query.")
    entries = {"AGENTS.md": guide}
    for host, path in {"claude-code": "CLAUDE.md", "gemini-cli": "GEMINI.md",
                       "cursor": ".cursor/rules/00-engineering.mdc",
                       "kiro": ".kiro/steering/engineering.md"}.items():
        if host in config.get("agents", []):
            entries[path] = "Follow the engineering section in AGENTS.md for applicable project guidance."
    markers = old.get("managed", {})
    for name, body in entries.items():
        path = child(project, name)
        data = existing(path)
        if name.endswith(".mdc") and not data:
            data = b"---\nalwaysApply: true\n---\n"
        if name.endswith(".mdc") and name not in markers and path.exists():
            raise ValueError(f"Review existing Cursor rule before enabling: {path}")
        desired[path] = managed(data, body)
    ignore = child(project, ".gitignore")
    desired[ignore] = managed(existing(ignore), "/" + folder + "/local.yaml", comment=True)
    lock["managed"] = sorted(entries)
    if old != lock:
        desired[lockfile] = dump(lock)
    if args.command == "init" and old:
        require(old == lock, "Existing selection changed. Use sync for upgrades")
    changes = {}
    for path, value in desired.items():
        original = path.read_bytes() if path.exists() else None
        if original != value:
            changes[path] = original, value
    return project, changes


def replace(path, data):
    if data is None:
        path.unlink()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        f.write(data)
    try:
        if path.exists():
            tmp.chmod(path.stat().st_mode)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def execute(project, changes, apply):
    done = []
    try:
        for path, (before, after) in changes.items():
            name = path.relative_to(project).as_posix()
            print(("delete " if after is None else "create " if before is None else "update ") + name)
            if not apply:
                lines = [ (v or b"").decode("utf-8", "replace").splitlines() for v in (before, after)]
                for line in difflib.unified_diff(*lines, fromfile=name, tofile=name, lineterm=""):
                    print(line)
            else:
                require((path.read_bytes() if path.exists() else None) == before,
                        f"Concurrent change: {path}")
                replace(path, after)
                done.append(path)
    except Exception:
        for path in reversed(done):
            replace(path, changes[path][0])
        raise
    print(len(changes), "files changed" if apply else "proposed changes")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("init", "sync", "check"):
        p = sub.add_parser(command)
        p.add_argument("project", type=Path)
        p.add_argument("--folder", default=".engineering")
        p.add_argument("--source", action="append", default=[])
        p.add_argument("--config", type=Path)
        if command != "check":
            p.add_argument("--apply", action="store_true")
        if command == "init":
            p.add_argument("--select", action="append")
            p.add_argument("--agent", choices=["codex", "cursor", "claude-code", "chatgpt",
                                               "kiro", "gemini-cli"], action="append")
            p.add_argument("--mode", default="snapshot", choices=["shared", "snapshot"])
            p.add_argument("--preset", default="recommended",
                           choices=["recommended", "minimal", "standards-only", "ai-only", "custom"])
    p = sub.add_parser("route")
    p.add_argument("config", type=Path)
    p.add_argument("intent")
    for flag in ("code", "private", "write"):
        p.add_argument("--" + flag, action="store_true")
    args = parser.parse_args()
    if args.command == "route":
        print(json.dumps(route(read(args.config, "config"), args.intent, code=args.code,
                               private=args.private, write=args.write), indent=2))
        return 0
    project, changes = prepare(args)
    execute(project, changes, getattr(args, "apply", False))
    return int(args.command == "check" and bool(changes))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, yaml.YAMLError, jsonschema.ValidationError,
            subprocess.CalledProcessError, KeyError, TypeError) as error:
        sys.exit(f"Error: {error}")
