# Working with a consumer project

## Select and preview

Run the tool from a trusted local checkout. Give it the path to an existing, separate project. A project can use local documentation without installing Python. CLI automation needs the dependencies from tooling/engineering-cli/requirements.txt.

```sh
python tooling/engineering-cli/src/engineering.py init ../app --agent codex --agent cursor
python tooling/engineering-cli/src/engineering.py init ../app --agent codex --agent cursor --apply
python tooling/engineering-cli/src/engineering.py check ../app
```

A preview lists complete changes. Omit --apply for a dry run. Check exits 1 for pending changes and fails on unmanaged collisions or local snapshot edits. The default folder is .engineering. Pass the same --folder on subsequent commands for a custom path.

| Preset | Starter selection |
| --- | --- |
| recommended | Completion plus hints from root go.mod and tsconfig.json |
| standards-only | The same starter standards without selecting an AI workflow |
| minimal | Navigation and settings only |
| ai-only | Read-only module explanation |
| custom | Explicit --select choices |

Repeated --select arguments replace starter choices. To select just one skill in a custom folder, preview this on a fresh project.

```sh
python tooling/engineering-cli/src/engineering.py init ../app --folder docs/tooling --select grill-me
```

The snapshot includes grilling and the applicable upstream license. Required dependencies are transitive. Recommendations stay optional. Catalog paths preserve their source layout. Agent skills are read on demand. Native installation and deep stack inspection are agent procedures, outside the snapshot command.

## Configure projects and sources

Adapt [the scoped configuration](../../tooling/engineering-cli/examples/project.yaml) and validate against [the schema](../../tooling/engineering-cli/schemas/config.json). A supplied config is authoritative. Use source-qualified IDs. A root scope and matching parent directories apply together. Resolve explicit project exceptions and confirmed rules first. For conflicting source rules use higher priority, then human review for ties. Mechanical detection covers matching keys in catalog rules maps. Review text separately.

```sh
python tooling/engineering-cli/src/engineering.py init ../app --config tooling/engineering-cli/examples/project.yaml
python tooling/engineering-cli/src/engineering.py sync ../app --config ../candidate.yaml --source common=../reviewed-checkout
```

Use --apply on the reviewed invocation. Re-run check with the same source bindings. Keep the config, lock, snapshot and navigation changes in one consumer commit. To roll back, revert that consumer commit or resync with the old config and checkout. Inspect removed entries before applying. Empty directories can remain. Changes to managed markers require manual reconciliation. When dropping an agent, review and remove its old hint explicitly.

By default common points at this checkout. Set up other reviewed local sources with repeated --source alias=directory or an optional ~/.engineering/config.yaml.

```yaml
repositories:
  common: D:/knowledge/ai-engineering
  team: D:/knowledge/team
```

The CLI reads release.yaml and catalog.yaml from each resolved source. The version label must match. Repository URLs are provenance only. Use local Git to check out the intended commit before previewing. A raw external repository needs a reviewed local catalog wrapper. Do not run downloaded scripts to create it. Source roots and snapshot storage must be separate.

Snapshot mode copies selected files and records byte hashes. Git HEAD identifies the checkout base, including during local development where the selected working files may differ. For release use, verify clean source checkouts. Shared mode (--mode shared at init) refers to local paths in the lock and needs those paths to stay available. Treat that lock as machine-specific. Keep machine settings and credentials out of tracked files. local.yaml is reserved and ignored.

## Provider policy

```sh
python tooling/engineering-cli/src/engineering.py route tooling/engineering-cli/examples/project.yaml calls --private --code
python tooling/engineering-cli/src/engineering.py route tooling/engineering-cli/examples/project.yaml public-docs --private
```

Expect only the local graph in the first case and no permitted providers in the second. Include --write when evaluating a write. Route returns eligible profiles and never makes a request. The caller is responsible for classifying the payload and enforcing the result.

Project knowledge stays off by default. If explicitly enabled, choose a project root or separately approved knowledge checkout. Reuse existing glossary, rules, decisions, architecture, modules and workflow paths. A shared contribution remains a separate action.
