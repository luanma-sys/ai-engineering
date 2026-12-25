# Agent entry points

The CLI always prepares a short AGENTS.md navigation block. Choose additional host hints with repeated --agent flags. Inspect how the actual host loads instructions before relying on them.

| Value | Prepared entry | Host verification |
| --- | --- | --- |
| codex | AGENTS.md | Ask for the exact scoped files used for one change. |
| cursor | .cursor/rules/00-engineering.mdc | Open a matching file and verify navigation. Preserve existing rules. |
| claude-code | CLAUDE.md | Confirm existing instructions and the new link are both loaded. |
| gemini-cli | GEMINI.md | Verify the project context includes the link. |
| kiro | .kiro/steering/engineering.md | Confirm steering reaches the project guide. |
| chatgpt | AGENTS.md as portable instructions | Supply the guide, config, lock and selected files through authorized project context. |

For restricted hosts provide proposed file changes in chat. Never claim to have installed or tested native support from a successful file write alone.
