"""Run offline checks against the maintained repository."""
import re
from urllib.parse import unquote

import yaml

from core import CLI, ROOT, child, digest, read, require, visit


DOMAINS = {"engineering", "ai", "tooling", "docs"}
ROOT_FILES = {"README.md", "AGENTS.md", "CHANGELOG.md", "CONTRIBUTING.md",
              "catalog.yaml", "release.yaml", "LICENSE", "LICENSE.md"}


def check_layout(root):
    """Enforce placement. Reviewers judge whether each name explains a task."""
    for path in root.iterdir():
        if path.name.startswith("."):
            continue
        allowed = DOMAINS if path.is_dir() else ROOT_FILES
        require(path.name in allowed, f"Unexpected root entry: {path.name}")
    for name in sorted(DOMAINS):
        domain = root / name
        for entry in ("README.md", "00-index.md"):
            require((domain / entry).is_file(), f"Missing navigation: {name}/{entry}")
        for folder in domain.iterdir():
            if folder.is_dir():
                require(folder.name not in {"utils", "misc", "helpers", "base", "general",
                                            "shared", "other", "common", "capabilities"},
                        f"Name the task owned by {folder.relative_to(root)}")
    for scenario in (root / "ai").iterdir():
        if scenario.is_dir() and scenario.name != "third-party":
            require((scenario / "00-index.md").is_file(), f"Missing AI index: {scenario.name}")


def validate():
    check_layout(ROOT)
    catalog = read(ROOT / "catalog.yaml", "catalog")
    visit(catalog, catalog)
    paths = set()
    rule_ids = set()
    for key, item in catalog.items():
        path = child(ROOT, item["path"])
        require(path.is_file() and path not in paths, f"Missing or repeated path: {path}")
        paths.add(path)
        for ref in item.get("recommends", []):
            require(ref in catalog, f"Missing recommendation {ref}")
        text = path.read_text(encoding="utf-8")
        if item["kind"] == "skill":
            require(item["path"].startswith("ai/"), f"Skill outside ai/: {key}")
            parts = text.split("---", 2)
            require(path.name == "SKILL.md" and len(parts) == 3 and not parts[0],
                    f"Missing skill header: {key}")
            meta = yaml.safe_load(parts[1])
            require(meta["name"] == key and meta["description"], f"Invalid skill header {key}")
        if item["kind"] == "standard":
            for title in ("Purpose", "Applicability", "Rules", "Constraints", "Examples", "Verification"):
                require(f"## {title}\n" in text, f"Missing {title} in {key}")
            ids = re.findall(r"(?m)^([A-Z]+-[0-9]+) ", text)
            require(ids, f"Missing rule ID in {key}")
            for rule in ids:
                require(rule not in rule_ids, f"Repeated rule ID {rule}")
                rule_ids.add(rule)
    indexed = set()
    for md in ROOT.rglob("*.md"):
        rel = md.relative_to(ROOT)
        if "third-party" in rel.parts or any(p.startswith(".") for p in rel.parts):
            continue
        text = md.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            target = unquote(link.split("#")[0])
            if not target or "://" in target:
                continue
            location = (md.parent / target).resolve()
            require(location.is_relative_to(ROOT) and location.exists(), f"Broken link {rel}: {link}")
            if md.name == "00-index.md":
                indexed.add(location)
        subject = (rel.parts[0] == "engineering" and md.name not in {"README.md", "00-index.md"}
                   and not md.name.endswith(".template.md"))
        if md.name == "SKILL.md" or subject:
            require(md in paths, f"Uncatalogued {rel}")
    require(not paths - indexed, f"Missing index links: {paths - indexed}")
    for config in (CLI / "examples").glob("*.yaml"):
        read(config, "config")
    vendor = ROOT / "ai/third-party/matt-pocock"
    source = read(vendor / "source.yaml")
    require(re.fullmatch("[a-f0-9]{40}", source["commit"]) and source["repository"]
            and source["license"] and "LICENSE" in source["files"], "Incomplete provenance")
    actual = {p.relative_to(vendor).as_posix(): digest(p.read_bytes())
              for p in vendor.rglob("*") if p.is_file() and p.name != "source.yaml"}
    require(actual == source["files"], "Unexpected third-party files or content")
    print(f"Verified {len(paths)} modules, {len(rule_ids)} rules and {len(actual)} upstream files.")


if __name__ == "__main__":
    validate()
