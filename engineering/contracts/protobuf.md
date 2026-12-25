# Protobuf field retirement

## Purpose

Prevent accidental reinterpretation of a wire field.

## Applicability

Removal of previously published fields.

## Rules

PROTO-001 · Reserve the numbers of retired fields.

## Constraints

Never assign a retired number to another field. Allocate a fresh number.

## Examples

Good: reserved 7; after removing field 7. Bad: assign 7 to a different field.

## Verification

Diff against the released schema, check reserved numbers and run the project compatibility check. Report a missing baseline.
