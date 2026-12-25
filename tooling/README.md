# Engineering tools

The [engineering CLI](00-index.md) resolves catalog IDs, previews changes and verifies project snapshots. All commands run from the repository root and accept a separate consumer path. Use Python 3.13 with an isolated environment.

```sh
python -m pip install -r tooling/engineering-cli/requirements.txt
python tooling/engineering-cli/src/validate.py
python -m unittest discover -s tooling/engineering-cli/tests -v
```

Use the [operations guide](../docs/guides/operations.md) before applying updates. The tool does not install native skills or call remote providers.
