# External knowledge providers

Start with the [selection and permissions guide](selection-guide.md). Use [connect](connect/SKILL.md) for explicit setup.

| Transport | Profile setup | Verification and fallback |
| --- | --- | --- |
| Local documents | Choose an approved root. Restrict lookup to the selected files. Keep credentials and caches out of scope. | Find a known heading or PDF passage and cite its location. Report unreadable documents. |
| Local MCP | Follow the [CodeGraph checklist](codegraph/README.md) for a code index. | Compare a known caller with a local search. |
| Remote MCP | Bind the approved host endpoint and credential reference in local settings. Mark network internal or external. | Inspect available read operations and test with a public fixture. |
| HTTP | Choose internal or external scope. Register base URL, allowed operations and authentication in the local profile. | Test a documented read against non-sensitive input and check the response schema. |

[Example project profiles](../../tooling/engineering-cli/examples/project.yaml) are illustrative. Never check in credentials.
