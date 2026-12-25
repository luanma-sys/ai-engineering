---
name: sync
description: "Preview a selected upgrade or resynchronize reviewed snapshots."
---

# Preview a selected upgrade or resynchronize reviewed snapshots

## Procedure

Read the current config and lock. Prepare a candidate config and matching local checkout for each changed source. Run sync PROJECT --config FILE with required --source bindings. Inspect relevant changes and identify tightened rules. Apply only an explicitly requested upgrade. Run check with the same source bindings.

## Result

Report versions, changed modules, verification and how to restore the previous project commit.
