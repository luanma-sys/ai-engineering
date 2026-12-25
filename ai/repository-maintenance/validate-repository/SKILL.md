---
name: validate-repository
description: "Validate catalog integrity and integration behavior."
---

# Validate catalog integrity and integration behavior

## Procedure

From the trusted engineering checkout run python tooling/engineering-cli/src/validate.py and python -m unittest discover -s tooling/engineering-cli/tests -v. Inspect changed paths and third-party metadata. Distinguish local evidence from host tests.

## Result

For a layout change, also use review-directory-structure on the affected domain. Verify that unique owners, entry points and stable catalog IDs survived. Return commands, exit codes, three navigation checks and any unverified host or provider.
