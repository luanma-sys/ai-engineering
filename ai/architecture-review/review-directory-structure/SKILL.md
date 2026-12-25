---
name: review-directory-structure
description: Test whether a project's folders communicate its use cases and identify ambiguous ownership.
---

# Review directory structure

Use inspect-project to identify the target scope, project boundaries and platform constraints. Follow the screaming-architecture standard. Start with the visible tree, excluding caches and generated or vendored internals. Choose three likely tasks and predict the path to each without reading an index. Check the predictions against the files and public entry points.

Trace a reusable operation across scenarios. Mark duplicate implementations, unexplained technical groupings and misleading names. For a documentation repository, try one lookup, one contribution and one maintenance task. Separate required platform paths from accidental structure.

Report a table of task, predicted path, actual owner, ambiguity and evidence. Include a minimal proposed tree and affected links, module IDs, callers, tests and migration risks. Distinguish structural checks from human judgment. Read only unless a separate implementation request authorizes changes.
