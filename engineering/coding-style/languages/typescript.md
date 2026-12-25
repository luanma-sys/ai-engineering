# TypeScript boundary checks

## Purpose

Keep unchecked input out of typed internal code.

## Applicability

New or changed TypeScript input boundaries.

## Rules

TS-001 · Narrow unknown input before using domain fields. Keep runtime validation aligned with the type.

## Constraints

Avoid assertions as a replacement for validation. Use a guard or a schema parser.

## Examples

Good: parse a request with a checked schema. Bad: cast parsed JSON directly to a User.

## Verification

Run the project type checker and test missing, wrong-type and valid field values.
