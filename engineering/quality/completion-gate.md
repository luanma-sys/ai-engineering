# Completion gate

## Purpose

Make a completion claim reproducible.

## Applicability

Any implementation or review that adopts this gate.

## Rules

QUAL-001 · Map each requested behavior to evidence. Record the actual commands, scope, outcomes and any remaining gaps.

## Constraints

Never report an unexecuted test as passing. Label it unverified and explain the blocker.

## Examples

Good: unit tests passed, database migration unverified because the fixture is missing. Bad: all checks passed after a build only.

## Verification

Match every claimed outcome to a command result or inspected artifact. Check skipped cases separately.
