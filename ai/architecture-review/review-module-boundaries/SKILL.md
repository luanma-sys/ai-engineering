---
name: review-module-boundaries
description: Review ownership, public entry points and callers that bypass a module boundary.
---

# Review module boundaries

Read module-boundaries and request the map-module procedure for the selected behavior. Locate the owner and public surface. Trace one supported consumer and one caller that reaches into implementation details. Verify suspected violations against declared exceptions and tests.

Return caller, file location, affected operation, violated obligation and a minimal alternative. Identify any evidence gaps. Propose a boundary test without editing code or persisting notes.
