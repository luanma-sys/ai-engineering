# MySQL migration checks

## Purpose

Keep schema changes compatible with the adopted rollout plan.

## Applicability

Table or constraint changes on MySQL.

## Rules

DB-001 · State key semantics, nullability, existing-data assumptions and a recovery plan.

## Constraints

Do not infer uniqueness from a sample. Check all affected keys before tightening constraints.

## Examples

Good: preflight duplicate keys on a representative fixture. Bad: assume a new unique key can never fail.

## Verification

Exercise the migration with duplicate, missing and valid keys in an isolated fixture. Record the recovery result.
