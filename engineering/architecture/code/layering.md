# Code layering and dependency direction

Use inside a software project when a use case touches infrastructure. Identify the behavior being delivered, the policy that must stay stable and the adapters that may change. Draw allowed imports separately from runtime calls.

For a reservation use case, the application can depend on a calendar port it owns. A database adapter implements that port. The composition entry point supplies the adapter. Runtime calls reach the database while application source imports only its contract.

To review a proposed layer, state the decision it owns and one dependency it prevents. Prefer a direct call when a new layer would only forward arguments. Inspect actual imports, check for cycles and exercise the policy with a substitute adapter. Keep repository layout decisions separate from import rules.
