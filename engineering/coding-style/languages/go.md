# Go change checks

## Purpose

Preserve reviewable formatting and error semantics.

## Applicability

Handwritten Go code in the selected scope.

## Rules

GO-001 · Format changed source with gofmt. Preserve error identity when callers need to classify it.

## Constraints

Avoid string matching to classify wrapped errors. Use errors.Is or errors.As where identity is part of the contract.

## Examples

Good: errors.Is(err, fs.ErrNotExist). Bad: matching the English error text.

## Verification

Run gofmt -l on touched Go files. Run the affected package tests and include a wrapped error case.
