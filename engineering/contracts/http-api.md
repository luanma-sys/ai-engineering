# HTTP compatibility

## Purpose

Protect existing clients when a response changes.

## Applicability

Changes to a published HTTP contract.

## Rules

HTTP-001 · Compare status, fields, nullability and errors with a released baseline. Document incompatible changes and migration.

## Constraints

Do not silently replace a required response field. Retain compatibility or publish a migration path.

## Examples

Good: retain id during migration. Bad: replace id with key for all clients in place.

## Verification

Exercise an existing consumer fixture against the changed endpoint. Mark missing baselines unverified.
