"""Catalog resolution and provider policy. No network or file writes."""
import hashlib
import json
import re
from pathlib import Path

import jsonschema
import yaml

CLI = Path(__file__).resolve().parents[1]
ROOT = CLI.parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        require(len(mapping) == len(node.value), f"Duplicate YAML key at {node.start_mark}")
        return mapping


def read(path, schema=None):
    data = yaml.load(path.read_text(encoding="utf-8-sig"), Loader=UniqueLoader)
    if schema:
        validate_schema(data, schema)
    return data


def validate_schema(data, schema):
    spec = json.loads((CLI / "schemas" / (schema + ".json")).read_text(encoding="utf-8"))
    jsonschema.validate(data, spec)


def dump(data):
    return yaml.safe_dump(data, sort_keys=False, allow_unicode=True).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def child(root, relative):
    """Reject traversal, Windows device paths, links and junctions."""
    parts = relative.split("/")
    current = root
    for part in parts:
        require(re.fullmatch(r"[\w. @+-]+", part) and part.lower() != ".git"
                and not part.endswith((".", " "))
                and not re.fullmatch(r"(?i:con|prn|aux|nul|com\d|lpt\d)(\..*)?", part),
                f"Unsafe relative path: {relative}")
        current = current / part
        require(not current.is_symlink() and not getattr(current, "is_junction", lambda: False)()
                and current.resolve().is_relative_to(root.resolve()), f"Unsafe link: {current}")
    return current


def visit(catalog, selections):
    resolved = {}
    active = set()

    def add(key):
        require(key in catalog, f"Missing module: {key}")
        require(key not in active, f"Dependency cycle at {key}")
        if key in resolved:
            return
        active.add(key)
        for dependency in catalog[key].get("requires", []):
            add(dependency)
        active.remove(key)
        resolved[key] = catalog[key]

    for key in selections:
        add(key)
    return resolved


def selected(config, catalogs):
    """Resolve independently for each path. Unrelated subtrees may use different rules."""
    sources = {s["id"]: s for s in config["sources"]}
    require(len(sources) == len(config["sources"]), "Duplicate source alias")
    base = list(config.get("modules", []))
    method = config.get("ai", {}).get("default-methodology")
    if method:
        base.append(method)
    scopes = [(".", base)]
    for row in config.get("scopes", []):
        path = row["path"].removesuffix("/")
        if path != ".":
            child(ROOT, path)
        scopes.append((path, row["standards"]))
    output = {}
    for scope, keys in scopes:
        expanded = {}
        for ref in keys:
            alias, key = ref.split(":")
            require(alias in sources, f"Unknown source: {alias}")
            for name, item in visit(catalogs[alias], [key]).items():
                expanded[alias + ":" + name] = item
        output.setdefault(scope, {}).update(expanded)
    for scope in output:
        policy = {}
        for parent, items in output.items():
            if parent != "." and scope != parent and not scope.startswith(parent + "/"):
                continue
            for ref, item in items.items():
                priority = sources[ref.split(":")[0]].get("priority", 100)
                for rule, value in item.get("rules", {}).items():
                    pair = (rule, priority)
                    require(pair not in policy or policy[pair] == value,
                            f"Conflicting mandatory rule {rule} at {scope} (priority {priority})")
                    policy[pair] = value
    return output


def route(config, intent, *, write=False, code=False, private=False):
    """Return eligible profile references. This is a policy decision, never a request."""
    options = []
    seen = set()
    for provider in config.get("ai", {}).get("knowledge-bases", []):
        key = provider["id"]
        require(key not in seen, f"Duplicate knowledge provider: {key}")
        seen.add(key)
        if not provider.get("enabled", True) or intent not in provider["use-for"]:
            continue
        permissions = provider.get("permissions", {})
        if not permissions.get("write" if write else "read", not write):
            continue
        remote = provider["network"] != "local" or provider["deployment"] != "local"
        if remote and ((code and not permissions.get("send-source-code", False))
                       or (private and not permissions.get("send-private-project-data", False))):
            continue
        options.append((remote, key, provider["profile"]))
    return [{"id": k, "profile": p} for _, k, p in sorted(options)]
