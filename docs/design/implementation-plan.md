# First release · local tickets

Source of acceptance criteria: [design specification](specification.md). Use this board locally. Publication, release tagging and installation into other projects are separate actions.

| ID | Blocked by | Deliverable | Acceptance evidence |
| --- | --- | --- | --- |
| ENG-01 | — | Human and agent navigation, decisions, document templates | A new contributor can choose one module and find its verification procedure. |
| ENG-02 | 01 | Selective setup and lock file | Preview shows changes, apply preserves instructions, repeat produces no diff. |
| ENG-03 | 02 | Multi-source selection, shared mode and upgrades | Detect cycles, equal-priority conflicts, drift and unsafe paths. A changed snapshot can be reverted with its lock. |
| ENG-04 | 01 | Document-driven methods and Matt adapters | Select one method independently of architecture. Check dependencies and upstream provenance. |
| ENG-05 | 02 | External provider selection | Local and remote profiles route by intent. Reject unauthorized transmission and writes. |
| ENG-06 | 01 | Module review and project knowledge | A review with persistence off returns candidates in conversation. No files change. |
| ENG-07 | 06 | Common knowledge contribution | Identify overlap, remove private facts and hold a draft for review. |
| ENG-08 | 03,04,05,07 | Local checks and CI | Run catalog checks and the offline integration suite. Record untested host integrations. |

Automated evidence lives in [tests](../../tooling/engineering-cli/tests/). Use [manual scenarios](acceptance.md) for host-dependent behavior.
