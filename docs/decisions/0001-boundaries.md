# ADR 0001 · Separate shared guidance, project knowledge and providers

Accepted in the design interview (Q1–Q52).

* Default to human-readable engineering guidance. Place agent-only behavior under `ai/` so someone reading a standard needs no tooling.
* Keep the project entry point short. Ship selected dependencies in a configurable snapshot for offline review and reproducible upgrades. Shared mode trades portability for less duplication.
* Give each source an alias. Keep config, lock and managed files together. Project decisions and glossary stay outside the snapshot so updates cannot replace them.
* Make persistence opt-in. Reading a module and publishing a practice have different audiences and permissions. Separate review, project recording and contribution.
* Keep providers independent. Local documents, MCP and HTTP have distinct transport and data boundaries. The service owns credentials and indexes.
* Preserve upstream bytes and attribution. Keep overrides in local workflow instructions so an upgrade is reviewable.
* Use English for maintained documentation. The user and host choose the interaction language.
