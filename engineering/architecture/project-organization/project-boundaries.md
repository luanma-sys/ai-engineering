# Decide project boundaries

Use this guide before choosing project directories or splitting a deliverable. Inventory the artifacts people publish, deploy, test or maintain independently. Record an owner, consumers, public entry point and verification command for each artifact.

For a documentation product with a supporting CLI, readers should reach subjects directly. Keep the CLI implementation, its tests and dependency declarations in its own subtree. A new CLI dependency should not affect someone reading an architecture note.

Separate the following decisions.

- Repository placement determines where work is versioned and reviewed.
- Project boundaries determine what is delivered and who owns it.
- Code layering determines which internal components may depend on others.

Check the proposed boundary against a realistic change. A user should be able to identify the owner, affected artifacts and required checks. If every small change spans several supposed projects, revisit the split.
