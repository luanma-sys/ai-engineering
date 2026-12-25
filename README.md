# ai-engineering

Shared engineering standards and opt-in AI workflows for software projects. Start with a single rule, a module review or a scoped snapshot. No external knowledge service is required.

[Engineering guidance](engineering/README.md) · [AI workflows](ai/README.md) · [CLI and checks](tooling/README.md) · [Repository documentation](docs/README.md)

| I want to… | Start here |
| --- | --- |
| Ask an agent to set up an existing project | [Agent entry point](AGENTS.md) |
| Preview a snapshot and choose modules | [Onboarding and updates](docs/guides/operations.md) |
| Understand a module without creating documents | [Read-only explanation](ai/project-retrospective/explain-module/SKILL.md) |
| Choose Matt Pocock, AWS AI-DLC or Kiro Spec | [Method selection](ai/development-methodologies/selection-guide.md) |
| Connect a document directory, MCP or HTTP service | [Knowledge providers](ai/knowledge-bases/00-index.md) |
| Review or propose a reusable practice | [Contribution guide](CONTRIBUTING.md) |

## Try a local preview

Use a trusted local checkout, Python 3.13 and a separate consumer project. Install the dependencies in an isolated environment. Replace `../app` with your project path.

```sh
python -m pip install -r tooling/engineering-cli/requirements.txt
python tooling/engineering-cli/src/engineering.py init ../app --select completion --select explain-module
```

Review the diff. Repeat with `--apply` to write the selected snapshot. Run `python tooling/engineering-cli/src/engineering.py check ../app` to verify it. The CLI makes no remote requests. [Example configuration](tooling/engineering-cli/examples/project.yaml) shows per-directory adoption and provider permissions.

For agent-assisted setup, give the agent this repository URL and the target project path. Ask for a preview of relevant modules and existing instructions. Private sources require existing access or a local checkout. Never paste credentials into a prompt.

## Engineering guidance

| Area | First entries |
| --- | --- |
| [Architecture](engineering/architecture/00-index.md) | Cross-project principles, repository organization and code boundaries |
| [Coding style](engineering/coding-style/00-index.md) | Go and TypeScript |
| [Contracts](engineering/contracts/00-index.md) | HTTP compatibility and Protobuf retirement |
| [Database](engineering/database/00-index.md) | MySQL migration checks |
| [Testing](engineering/testing/00-index.md) | Observable behavior and isolation |
| [Quality](engineering/quality/00-index.md) | Completion evidence |

These are starter rules. Each consumer chooses applicable entries. They do not describe a particular business system.

## Repository map

- [AI-only resources](ai/00-index.md) and [catalog](catalog.yaml)
- [Design specification](docs/design/specification.md), [decisions](docs/decisions/0001-boundaries.md) and [local delivery tickets](docs/design/implementation-plan.md)
- [Change log](CHANGELOG.md) and [upstream attribution](ai/third-party/matt-pocock/LICENSE)

Development version. Local CLI tests cover file operations and provider selection. Review [host-specific scenarios](docs/design/acceptance.md) before relying on an agent or live provider.
