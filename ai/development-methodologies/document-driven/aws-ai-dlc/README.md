# AWS AI-DLC · delivery by work unit

Choose for multiple work units that need repeated decisions and review. This portable guide summarizes the [AWS adaptive workflow](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc/).

1. Inception: inspect existing behavior. Record intent, acceptance checks, open decisions and a dependency-ordered work breakdown. Explain omitted stages.
2. Construction: pick one ready unit. Write only relevant design and operational assumptions, implement a thin increment and run unit and integration checks. Review evidence before moving to the next unit. Return to inception if the scope changes.
3. Operations: hand off rollout, observability, rollback and remaining risks. Deployment requires separate authorization.

Keep a short unit ledger with owner, evidence, state and next decision. Resume from the first unverified unit.
