---
name: bootstrap
description: "Initialize a consumer project from a reviewed engineering repository URL."
---

# Initialize a consumer project from a reviewed engineering repository URL

## Procedure

Identify the project root and host. Reuse an existing checkout or clone the supplied URL with local Git and existing credentials. Keep that checkout outside the consumer. Inspect its AGENTS.md and scripts before use. Read the inspection and recommendation procedures. Preview with python tooling/engineering-cli/src/engineering.py init PROJECT from that checkout. Pass --folder for custom storage and --agent for host navigation. Confirm workflow changes. Apply the identical command with --apply, then run check with the same folder. If tools are unavailable supply the proposed files and verification commands.

## Result

Show selected modules, dependency reasons, paths, preserved user instructions and check result.
