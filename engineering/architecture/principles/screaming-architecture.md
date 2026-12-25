# Screaming architecture

## Purpose

A reader should be able to infer what a system does from its main directories and entry points. This standard applies [Robert C. Martin's use-case principle](https://blog.cleancoder.com/uncle-bob/2011/09/30/Screaming-Architecture.html) to both executable systems and document collections.

## Applicability

Use when adopting or reviewing a repository layout, introducing a domain or splitting a module. Review the first meaningful level inside required framework, packaging and vendor boundaries. Apply the same test to a service, a package or a collection of engineering guidance.

## Rules

SA-001 · Name navigation directories for a user goal, an owned concept or a decision. Group related material under the narrowest owner that explains its purpose.

SA-002 · Give a reused operation one authoritative implementation. A scenario owns its sequence, inputs, permissions and interpretation. Cross-scenario callers reference the same operation by stable ID.

SA-003 · Keep tool internals, generated artifacts, vendor code and configuration details behind their owning boundary. Respect paths imposed by a platform. Keep the upstream layout intact inside an explicit vendor area.

## Constraints

Avoid catch-all siblings such as misc, helpers, shared or utils at decision points. Name the task or keep a small item beside its caller. A technical label such as tests is useful inside a clearly named tool. Create a directory when it groups distinct responsibilities or a host requires it. One short subject can stay a file.

## Examples

- Good: book-delivery/reserve-slot and book-delivery/cancel-booking let a reader locate the two operations. Bad: separate controllers, services and helpers at the product root force the reader to reconstruct each operation.
- Good: project-onboarding and architecture-review both use inspect-project. Bad: each keeps its own copy of project inspection.
- Good: a document collection groups operating instructions by task. Bad: platform-independent knowledge is divided into markdown, pdf and text folders.

## Verification

Hide the README and choose three real tasks. Ask a new reader to predict the first directory, the authoritative file and a plausible alternative for each. Record ambiguous choices and missing destinations. Trace one shared operation to its owner and confirm every caller references it. After a move, test references, stable IDs and old consumer upgrades. Layout checks can find invalid paths. Assess meaning with a reader or a reviewer.
