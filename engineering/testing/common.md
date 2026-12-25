# Behavior tests

## Purpose

Protect observable behavior across refactoring.

## Applicability

Behavior changes under test.

## Rules

TEST-001 · Exercise a success case and a relevant failure or boundary case using isolated test data.

## Constraints

Avoid relying on prior test state. Construct a fresh fixture or restore state deterministically.

## Examples

Good: create a new store per test. Bad: depend on another test seeding the store.

## Verification

Run the focused case alone and in the affected suite. Confirm both observe the same outcome.
