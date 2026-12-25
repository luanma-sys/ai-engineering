# ADR 0002 · Organize by use case and maintain one copy

Accepted. Applies the [screaming architecture standard](../../engineering/architecture/principles/screaming-architecture.md) to this collection.

## Choices

The root exposes engineering guidance, AI tasks, tools and repository documentation. Indexes route readers to the owning file. Vendor material belongs inside its domain and retains its original layout. A template sits next to its owner. Keep a small topic in a file until more structure is useful.

Project inspection supplies evidence to both onboarding and architecture review. Its single implementation lives under ai/skills. Module mapping has a clear owner in project retrospective. Architecture review calls it by ID. Put sequencing, permissions and scenario-specific output at the call site. Declare required modules in catalog.yaml so a selective snapshot contains the actual implementation.

Organization guides concern ownership, workspaces and deliverables. Code guides concern internal dependencies. Principles can inform both. A monorepo is an optional layout choice.

## Migration

Existing IDs remain valid. The new CLI lives in tooling/engineering-cli/src. Update external script invocations. From the new checkout preview sync against the existing consumer and review file moves before applying. Preserve the application config, custom folder and local edits. Use the same source bindings when running check. Existing snapshots continue to work from their own lock until updated.

## Navigation check

| Task | First destination | Owning entry |
| --- | --- | --- |
| Decide whether two projects belong together | engineering | [Monorepo guide](../../engineering/architecture/project-organization/monorepo.md) |
| Request a read-only structure review | ai | [Directory review](../../ai/architecture-review/review-directory-structure/SKILL.md) |
| Verify a catalog after moving files | tooling | [Repository validator](../../tooling/engineering-cli/src/validate.py) |

The layout validator checks fixed constraints. Review the table against new reader tasks when changing a domain.
