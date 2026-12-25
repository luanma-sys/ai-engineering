# ai-engineering
## Design specification · First release

**Status** Design agreed through Q52. See the [implementation plan](implementation-plan.md) and the [working configuration example](../../tooling/engineering-cli/examples/project.yaml). The design describes the target behavior. Host-dependent checks remain separate from automated tests.

**Audience** Engineers and AI agents working across multiple projects. Write repository documentation in English. Leave the language of agent interactions to the user and the host.

## 1. Ownership and boundaries

| Owner | Maintains |
| --- | --- |
| ai-engineering | Reusable engineering guidance, AI methodologies, skills, onboarding, integration guides and maintenance tools |
| Consumer project | Adopted sources and versions, scope, exceptions, technical facts, commands and optional project knowledge |
| External knowledge provider | Its own deployment, access controls, documents, indexes and search services |
| Local environment | Repository aliases, provider profiles, caches and references to credential managers |

An engineer can read the shared guidance without installing an agent. A project can use one skill, one standard, one methodology or a temporary review independently. All core flows work without a knowledge service.

## 2. Repository layout

```text
ai-engineering/
  README.md                        Human entry point
  AGENTS.md                        Short agent routing guide
  CONTRIBUTING.md
  CHANGELOG.md
  catalog.yaml                     Stable module IDs and dependency edges
  release.yaml                     Repository version
  engineering/
    architecture/                  Principles, project organization, code
    coding-style/
    contracts/
    database/
    testing/
    quality/
  ai/
    project-onboarding/
    project-retrospective/
    project-knowledge/
    knowledge-contribution/
    architecture-review/
    development-methodologies/     Document-driven and future methods
    knowledge-bases/
    agent-integration/
    skills/                       Reusable procedures
    repository-maintenance/
    third-party/                  Upstream material and licenses
  tooling/engineering-cli/        Implementation, schemas, examples and tests
  docs/                           Design, decisions and operating guides
  .github/workflows/
```

Each populated subject has a short `00-index.md` listing triggers, prerequisites and relative links. The root agent guide routes by intent. Create new subjects when content exists. Keep AI-specific guidance under `ai/`. Retain original third-party material separately and reference it from the relevant adapter or methodology.

### Content contract

Classify entries as standards, guidelines, patterns, practices, templates or references. Allow additional types through explicit catalog changes. Use stable IDs, applicability, requirement strength, required dependencies and recommendations. An adopted mandatory rule needs an observable check.

Every standard contains Purpose, Applicability, Rules, Constraints, Examples and Verification. Give both conforming and violating examples, plus a supported alternative for each prohibition. Use the same verification criteria for implementation and review. When evidence is missing, report the unverified condition.

## 3. Onboarding from one repository URL

1. Identify the host agent, accessible tools, project root and existing instructions. Use local Git and available SSH agent or credential manager access for private sources. Never request private keys in chat. If access fails, explain the missing access and use an available checkout when possible.
2. Inspect the stack, paths, project conventions and configured sources. Separate observed facts from inferred practices. Detect existing AGENTS.md, CLAUDE.md, Cursor rules and documentation.
3. Offer minimal, standards-only, ai-only, recommended or custom setup. Default to recommended. Show selected modules, reasons, required dependencies, optional additions and proposed changes. Confirm choices that alter architecture or development workflow.
4. Resolve required dependencies and detect cycles. Let the user choose recommended dependencies. Review unknown external material before use. Never execute scripts simply because a source contains them.
5. Preview the diff. Preserve existing instructions and update only clearly marked managed regions. Surface conflicts and unexpected local edits. Do not overwrite project knowledge.
6. Validate entry points, paths, versions and selected capabilities. A repeat run with unchanged inputs should leave files unchanged. A host without write access returns portable instructions and proposed file contents.

### Storage and updates

Use `.engineering/` by default. Its name and location are configurable and independent of the repository name and version. Record a custom location in the project entry point. The default layout is option D from Q25.

```text
<project>/
  AGENTS.md
  .engineering/
    config.yaml                    Project selections
    lock.yaml                      Resolved versions, commits and inventory
    local.yaml                     Optional machine settings, ignored by Git
    sources/<alias>/               Selected files and required dependencies
  docs/                            Optional existing or newly enabled project knowledge
```

Default to a selective local snapshot. Also support a shared local checkout. Optional global configuration at `~/.engineering/` supplies aliases, repository locations, cache and provider profiles. Project snapshots carry enough material for offline use. Report missing shared sources instead of silently switching versions.

Use one release version per engineering repository. Record upstream commits separately. Check updates on request, show only relevant changes and flag breaking rules. Apply upgrades explicitly and keep selection, lock and snapshot changes together for rollback. Preserve local edits and report conflicts before replacing managed content.

### Example configuration

This illustrates the intended behavior. Field spellings and identifiers are provisional until the schema is implemented. All paths and versions are examples.

```yaml
schema-version: 1
storage:
  mode: snapshot
sources:
  - id: common
    type: engineering
    repository: github.com/OWNER/ai-engineering
    version: v0.1.0
    priority: 100
scopes:
  - path: server/
    standards: [common:go, common:http-api]
  - path: web/
    standards: [common:typescript, common:http-api]
ai:
  default-methodology: common:document-driven/matt-pocock
  skills-mode: on-demand
  project-knowledge:
    enabled: false
  knowledge-bases: []
```

Multiple sources can include standards, external Markdown, skills and workflows. Use source-qualified IDs. Apply scoped project exceptions first, then confirmed project rules, higher-priority adopted sources, lower-priority sources and recommendations. Show conflicts between mandatory rules at equal priority for human resolution. Knowledge provider permissions remain in force regardless of content priority.

## 4. AI development methods and skills

Choose a development method independently of software architecture. Allow a project default and per-task overrides. Classify the first three approaches under document-driven development. Add other approaches as peers when ready.

| Approach | When to choose it | Typical artifacts or actions |
| --- | --- | --- |
| Matt Pocock | Unclear requirements or work split over multiple sessions | Interview, optional Wayfinder decision map, specification, tickets, implementation and review |
| AWS AI-DLC | Work organized into units with recurring design, implementation and validation | Inception, construction loops and operations |
| Kiro Spec | A feature with an explicit requirements, design and task trail | requirements.md, design.md and tasks.md |

For the Matt workflow, map `grill-me` to `grilling`. Offer `grill-with-docs` for domain documentation, `wayfinder` for long-running decisions, `to-spec` and `to-tickets` for planning, and `implement` or `implement-spec` for delivery. Document any external publication steps before enabling them.

Use Agent Skills directories with SKILL.md and optional references, templates and scripts. Default to reading on demand. Project-level and global installation are explicit options. Keep upstream revisions, licenses and attribution with imported files. Keep customizations separate. Adapt entry points for Codex, Cursor, Claude Code, ChatGPT, Kiro and Gemini CLI according to each host's actual capabilities. Provide readable instructions where native skills or tools are unavailable.

## 5. External knowledge access

The repository provides selection, installation, configuration, verification and troubleshooting guides. Provider installation occurs only on explicit request. A provider can be a local document tree, local MCP service such as CodeGraph, remote MCP service, or HTTP service on an internal or external network. Model transport, deployment and network scope independently.

**Q50 · Routing.** Choose the smallest relevant set of enabled providers by task, scope and declared use. For a term definition, consult the project glossary. For call paths, prefer an available code index and check important claims against current files. For internal API details, use the configured internal service. If unavailable, use permitted local evidence and report gaps.

**Q51 · Permissions.** Check read, write and outbound data permissions separately before each operation. Default to read-only. External transmission of source code and nonpublic project data is disabled by default. Apply this to search queries, snippets, paths and metadata as well as uploaded files. A read-only HTTP query can still disclose data. Skip a provider when a permitted request cannot be constructed. Keep credentials outside tracked files.

```yaml
# Illustrative entry under ai.knowledge-bases
- id: internal-api
  transport: http
  deployment: remote
  network: internal
  profile: company-api
  use-for: [internal-api]
  permissions:
    read: true
    write: false
    send-source-code: false
    send-private-project-data: false
```

## 6. Project reviews and shared knowledge

Project knowledge management is **off by default**. Temporary reviews remain available. Support a file, module, directory, repository, Git diff, version range or task set. Default to the current task's modules. Avoid automatic repository-wide scans.

| Capability | Result |
| --- | --- |
| explain-module, map-module, review-module | Explain responsibilities, trace relationships or assess design without extraction |
| deep-review-and-extract | Review a selected module and propose project rules, terminology and decisions |
| discover-and-extract | Explicitly search the selected scope for undocumented knowledge |
| check-knowledge-drift, reconcile-knowledge | Expose mismatches and propose corrections with evidence |

When persistence is off, return candidates in the conversation. When enabled, reuse configured paths for glossary, rules, decisions, architecture, modules and workflows. Support a separate project knowledge repository. Track inferred, proposed, confirmed and deprecated states. Only confirmed mandatory rules constrain later development. A mismatch may indicate stale documentation or a code defect.

**Q52 · Shared contribution pipeline.** Project extraction first produces project-level candidates. A separate contribution action evaluates approved project knowledge for reuse. Direct authoring, imported material and updates enter the same pipeline at candidate intake.

1. Compare against the target catalog. Classify each item as new, duplicate, extension, conflict or project-specific.
2. Assess reuse, remove sensitive details and replace business-specific examples. Check provenance and redistribution rights.
3. Select the correct template. Draft a new entry or patch the existing one. Update indexes and dependencies.
4. Validate the change and show a reviewable diff. Require human approval before formal inclusion. No automatic publication from a review.

## 7. First release acceptance

| Test | Expected result |
| --- | --- |
| Initialize a project with existing rules twice | Original content survives and the second run produces no additional changes |
| Choose one skill or standard in a renamed snapshot folder | Only selected content and required dependencies resolve |
| Configure two sources with conflicting mandatory rules of equal priority | The conflict is reported for resolution |
| Work offline with no provider installed | Local guidance and temporary reviews remain usable |
| Ask for a code trace with a local index and an external HTTP service | Route by capability and prevent unauthorized project data transmission |
| Run active extraction with persistence disabled | Return candidates without creating project knowledge files |
| Submit a duplicate project rule for generalization | Show the existing match and withhold publication |
| Check, apply and revert an upgrade | Show relevant changes and restore the earlier snapshot and lock together |

Provide local and GitHub Actions checks for links, YAML schemas, IDs, dependency cycles, skill entry points, index coverage, provenance and onboarding or upgrade fixtures. Keep design rationale in English under docs/design and docs/decisions. Prioritize a complete onboarding, review and contribution path before filling out the subject catalog.

**Implementation boundary** The precise CodeGraph distribution, provider-specific commands, final schema and real project selections must be verified against the selected tools and project checkout. No example in this document represents a configured service or a released version.
