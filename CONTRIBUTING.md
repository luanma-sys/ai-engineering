# Contributing

Apply the [screaming architecture standard](engineering/architecture/principles/screaming-architecture.md). Before adding a directory, name the task it serves and predict where a reader would look. Use one of the four domains in the [layout decision](docs/decisions/0002-use-case-layout.md). New domains require a documented use case, README.md, 00-index.md and a validator update.

Give a procedure one owner and reuse its stable ID through catalog dependencies. Keep scenario-specific sequencing in the caller. Use ai/skills for genuinely cross-scenario procedures without a narrower owner. Keep templates beside their owner. A single topic can stay in a file. Check three real navigation tasks and explain any ambiguous labels during review.

1. Compare the proposal against [existing IDs](catalog.yaml). Keep raw project evidence local. Follow [the contribution procedure](ai/knowledge-contribution/contribute/SKILL.md).
2. Add the smallest complete entry. Start with the [standard template](engineering/standard.template.md) for obligations. Use English and stable identifiers. Capture both conforming and failing behavior.
3. Register a path, kind, required modules and optional recommendations in catalog.yaml. Add a relative link to a 00-index.md. Use an explicit rules map for machine-comparable mandatory decisions, such as `rules: {field-reuse: forbidden}`. Semantic disagreements in prose require human review.
4. Document breaking changes, migration and external dependencies. Preserve original upstream files and their required attribution. Keep local overrides outside third-party.
5. Run the following from this checkout after installing the pinned requirements in an isolated environment.

```sh
python tooling/engineering-cli/src/validate.py
python -m unittest discover -s tooling/engineering-cli/tests -v
```

The validation workflow repeats these checks on Windows and Linux. Review [host scenarios](docs/design/acceptance.md) separately. Obtain human approval for formal inclusion. Keep releases and external publication explicit.
