# Decide whether to use a monorepo

Consider a single repository for several projects when they benefit from coordinated changes, common access rules and shared review. Check whether access isolation, independent release schedules or incompatible build requirements make separate repositories preferable.

For each candidate project, record its owner, build and test entry points, public dependencies and release unit. Show how one change to a shared contract reaches its dependents. Keep distinct projects discoverable by role. A single package with several internal layers does not require a workspace split.

Before adopting this layout, test an isolated change, a cross-project change and a rollback. Document how affected checks are selected and how ownership is enforced. This guide does not prescribe a monorepo for the engineering collection.
