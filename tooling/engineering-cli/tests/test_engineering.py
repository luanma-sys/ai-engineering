import contextlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import engineering as cli
from core import CLI, ROOT, dump, read, route, selected, visit
from validate import DOMAINS, check_layout


class Workflow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name).resolve()
        self.home = self.project / ".engineering"
        self.guide = self.project / "AGENTS.md"
        self.guide.write_bytes(b"# Local instructions\r\nKeep this.\r\n")
        self.original = self.guide.read_bytes()
        homedir = patch.object(Path, "home", return_value=self.project / "user")
        homedir.start()
        self.addCleanup(homedir.stop)

    def run_tool(self, command, *args, status=0):
        out = io.StringIO()
        with patch.object(sys, "argv", ["tool", command, str(self.project), *args]):
            with contextlib.redirect_stdout(out):
                self.assertEqual(cli.main(), status)
        return out.getvalue()

    def snapshot(self):
        return {p.relative_to(self.project): p.read_bytes()
                for p in self.project.rglob("*") if p.is_file()}

    def test_preview_and_repeat(self):
        before = self.snapshot()
        args = ("--agent", "cursor")
        self.assertIn("proposed", self.run_tool("init", *args))
        self.assertEqual(before, self.snapshot())
        self.run_tool("init", *args, "--apply")
        first = self.snapshot()
        self.assertTrue(self.guide.read_bytes().startswith(self.original))
        self.assertIn("alwaysApply: true", (self.project / ".cursor/rules/00-engineering.mdc").read_text())
        self.assertIn("0 files", self.run_tool("init", *args, "--apply"))
        self.run_tool("check")
        self.assertEqual(first, self.snapshot())

    def test_custom_selection(self):
        args = ("--folder", "docs/standards", "--select", "grill-me")
        self.run_tool("init", *args, "--apply")
        self.assertIn("0 files", self.run_tool("init", *args, "--apply"))
        home = self.project / "docs/standards"
        self.assertIn("docs/standards", self.guide.read_text())
        names = set(read(home / "lock.yaml")["scopes"]["."])
        self.assertEqual(names, {"common:grill-me", "common:grilling"})
        self.assertTrue((home / "sources/common/ai/third-party/matt-pocock/LICENSE").exists())
        self.assertFalse(self.home.exists())

    def test_consumer_round_trip_with_crlf(self):
        self.run_tool("init", "--select", "grill-me", "--apply")
        def git(*args):
            subprocess.run(["git", "-C", str(self.project), "-c", "core.autocrlf=true",
                            *args], capture_output=True, check=True)
        git("init", "--quiet")
        git("add", ".")
        with tempfile.TemporaryDirectory() as tmp:
            checkout = Path(tmp).resolve()
            git("checkout-index", "--all", "--prefix=" + checkout.as_posix() + "/")
            self.project = checkout
            self.run_tool("check")

    def test_all_matt_dependencies(self):
        self.run_tool("init", "--select", "matt-pocock", "--apply")
        self.assertEqual(len(list(self.home.rglob("SKILL.md"))), 12)
        self.run_tool("check")

    def test_single_owner_across_scenarios(self):
        self.run_tool("init", "--select", "bootstrap", "--select", "review-directory-structure",
                      "--select", "review-module-boundaries", "--select", "review-dependencies",
                      "--apply")
        resolved = read(self.home / "lock.yaml")["scopes"]["."]
        for module, path in {
            "inspect-project": "ai/skills/inspect-project/SKILL.md",
            "map-module": "ai/project-retrospective/map-module/SKILL.md",
            "screaming-architecture": "engineering/architecture/principles/screaming-architecture.md",
            "code-layering": "engineering/architecture/code/layering.md",
            "module-boundaries": "engineering/architecture/code/public-surface.md",
        }.items():
            self.assertEqual(resolved["common:" + module], "common/" + path)
            files = list((self.home / "sources").rglob("/".join(path.split("/")[-2:])))
            self.assertEqual(files, [self.home / "sources/common" / path])
        self.run_tool("check")

    def test_layout_rejects_misplaced_topics(self):
        for name in DOMAINS:
            directory = self.project / name
            directory.mkdir()
            for file in ("README.md", "00-index.md"):
                (directory / file).touch()
        check_layout(self.project)
        (self.project / "engineering/utils").mkdir()
        with self.assertRaisesRegex(ValueError, "Name the task"):
            check_layout(self.project)
        (self.project / "database").mkdir()
        with self.assertRaisesRegex(ValueError, "Unexpected root entry"):
            check_layout(self.project)

    def test_layout_requires_domain_navigation(self):
        for domain in DOMAINS:
            (self.project / domain).mkdir()
        with self.assertRaisesRegex(ValueError, "Missing navigation"):
            check_layout(self.project)

    def test_template_is_delivered_with_extraction(self):
        self.run_tool("init", "--select", "discover-and-extract", "--apply")
        candidate = self.home / "sources/common/ai/project-knowledge/project-candidate.template.md"
        self.assertTrue(candidate.is_file())
        self.assertFalse((self.project / "docs").exists())

    def test_offline_review(self):
        self.run_tool("init", "--select", "discover-and-extract", "--apply")
        config = read(self.home / "config.yaml", "config")
        self.assertFalse(config["ai"]["project-knowledge"]["enabled"])
        self.assertFalse((self.project / "docs").exists())
        self.assertEqual(route(config, "callers"), [])
        self.assertIn("common:deep-review-and-extract", read(self.home / "lock.yaml")["scopes"]["."])

    def test_shared(self):
        self.run_tool("init", "--mode", "shared", "--apply")
        self.assertFalse((self.home / "sources").exists())
        self.assertEqual(read(self.home / "lock.yaml")["shared"]["common"], ROOT.as_posix())
        self.run_tool("check")

    def test_local_drift(self):
        self.run_tool("init", "--apply")
        gate = self.home / "sources/common/engineering/quality/completion-gate.md"
        gate.write_text("user edit")
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "local snapshot change"):
            self.run_tool("sync", "--apply")
        self.assertEqual(self.snapshot(), before)

    def test_preserve_edited_instructions(self):
        self.run_tool("init", "--apply")
        self.guide.write_bytes(self.guide.read_bytes().replace(b"Read", b"Custom"))
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "managed text"):
            self.run_tool("sync", "--apply")
        self.assertEqual(before, self.snapshot())

    def test_real_multi_source_sync(self):
        secondary = self.project / "other"
        secondary.mkdir()
        (secondary / "release.yaml").write_text("version: v1")
        (secondary / "catalog.yaml").write_text("notes: {kind: reference, path: notes.md}")
        (secondary / "notes.md").write_text("extra context")
        config = read(CLI / "examples/project.yaml")
        config["sources"].append({"id": "extra", "version": "v1"})
        config["modules"].append("extra:notes")
        settings = self.project / "proposed.yaml"
        settings.write_bytes(dump(config))
        self.run_tool("init", "--config", str(settings), "--source", "extra=" + str(secondary),
                      "--apply")
        self.assertEqual((self.home / "sources/extra/notes.md").read_text(), "extra context")
        self.run_tool("check", "--source", "extra=" + str(secondary))

    def test_upgrade_and_revert(self):
        self.run_tool("init", "--apply")
        old = self.snapshot()
        source = self.project / "new"
        source.mkdir()
        (source / "release.yaml").write_text("version: v2")
        (source / "catalog.yaml").write_text("completion: {kind: standard, path: updated.md}")
        (source / "updated.md").write_text("new gate")
        config = read(self.home / "config.yaml")
        config["sources"][0]["version"] = "v2"
        candidate = self.project / "candidate.yaml"
        candidate.write_bytes(dump(config))
        args = ("--config", str(candidate), "--source", "common=" + str(source))
        self.assertIn("new gate", self.run_tool("sync", *args))
        self.run_tool("sync", *args, "--apply")
        self.assertFalse((self.home / "sources/common/engineering/quality/completion-gate.md").exists())
        self.run_tool("check", "--source", "common=" + str(source))
        candidate.write_bytes(old[Path(".engineering/config.yaml")])
        self.run_tool("sync", "--config", str(candidate), "--apply")
        self.assertEqual(old, {k: v for k, v in self.snapshot().items()
                               if k.parts[0] not in ("new", "candidate.yaml")})

    def test_invalid_path_and_unmanaged_files(self):
        for folder in ["../outside", ".git", "C:/bad", "one/../../bad", "a\\b", "NUL"]:
            with self.assertRaises(ValueError):
                self.run_tool("init", "--folder", folder, "--apply")
        gate = self.home / "sources/common/engineering/quality/completion-gate.md"
        gate.parent.mkdir(parents=True)
        gate.write_text("keep")
        with self.assertRaisesRegex(ValueError, "Unmanaged"):
            self.run_tool("init", "--apply")
        self.assertEqual(self.original, self.guide.read_bytes())

    def test_cycle_or_missing(self):
        for graph in [{"x": {"requires": ["x"]}}, {"x": {"requires": ["y"]}}]:
            with self.assertRaises(ValueError):
                visit(graph, ["x"])

    def test_conflicting_scopes(self):
        catalogs = {name: {"api": {"rules": {"field": name}}} for name in ("a", "b")}
        config = {"sources": [{"id": "a"}, {"id": "b"}],
                  "scopes": [{"path": "client", "standards": ["a:api"]},
                             {"path": "server", "standards": ["b:api"]}]}
        selected(config, catalogs)
        config["scopes"][1]["path"] = "client/api"
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            selected(config, catalogs)
        config["sources"][1]["priority"] = 200
        selected(config, catalogs)

    def test_policy(self):
        config = read(CLI / "examples/project.yaml", "config")
        self.assertEqual([r["id"] for r in route(config, "calls", code=True)], ["graph"])
        self.assertEqual(route(config, "calls", write=True), [])
        self.assertEqual(route(config, "public-docs", private=True), [])
        self.assertEqual(route(config, "public-docs")[0]["id"], "external")
        self.assertEqual(route(config, "glossary")[0]["id"], "docs")

    def test_rollback_on_apply_failure(self):
        real = cli.replace
        def fail_on_lock(path, data):
            if path.name == "lock.yaml":
                raise OSError("interrupted")
            real(path, data)
        original = self.snapshot()
        with patch.object(cli, "replace", fail_on_lock), self.assertRaises(OSError):
            self.run_tool("init", "--apply")
        self.assertEqual(original, self.snapshot())
