---
name: review-dependencies
description: Check declared dependency direction, cycles and coupling between code layers.
---

# Review dependencies

Use map-module and the code-layering guide. Establish allowed edges from project decisions before judging actual imports. Distinguish compile-time dependencies from runtime calls. Look for a concrete cycle or a forbidden dependency across one change path. A runtime call through a port may reverse the apparent import direction.

Return the edge list with paths and evidence. Show a violating chain, its effect and the smallest change that breaks it, or state which edges were checked without a finding. Keep uncertain edges explicit. Do not edit files.
