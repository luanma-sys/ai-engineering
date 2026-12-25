# Module boundaries

## Purpose

Make dependency direction reviewable.

## Applicability

Public APIs of a module with declared ownership.

## Rules

ARCH-001 · Document supported entry points and the direction of cross-module calls.

## Constraints

Avoid internal imports across an ownership boundary. Expose a reviewed operation on the owning module.

## Examples

Good: use the inventory reservation API. Bad: edit inventory internals from checkout.

## Verification

Trace inbound callers and check that cross-module tests use the public surface.
