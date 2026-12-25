# Tool tasks

- [Preview and synchronize](engineering-cli/src/engineering.py) a project using the [example configuration](engineering-cli/examples/project.yaml).
- [Check the catalog and layout](engineering-cli/src/validate.py) against the [catalog schema](engineering-cli/schemas/catalog.json).
- [Check project options](engineering-cli/schemas/config.json) and [resolve dependencies and provider permissions](engineering-cli/src/core.py).
- [Run the integration tests](engineering-cli/tests/test_engineering.py) before changing the CLI.
