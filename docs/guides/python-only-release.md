# Python-only release

This release is Python-first and contains the publishable automation toolkit:

- the `sbc` package and its type information;
- examples, tests, source-schema generation tools, and Sphinx documentation;
- the project icon used by the package documentation.
- a minimal Chrome session extractor in `extension/`, used only to export
  authenticated `.sbc` credentials for the Python client.

The extension contains no automation, media, bridge, spoofing, or BBB-action
code. The retired v5 automation extension remains local in `archive/` and is
excluded from the repository. Existing SBC sessions continue to load through
`sbc.client("meeting.sbc")`.

## Publishing layout

The repository `.gitignore` excludes archived extension files, local sessions,
BigBlueButton source checkouts, build outputs, and editor state. The Python
release is built from `pyproject.toml` and contains no dependency on
`actions.json`: action definitions are embedded in `sbc.operations` at runtime.

```powershell
python -m build --wheel
python -m pip install dist\smallblueclient-*.whl
```

The 4.0.7 schema catalog and action registry are checked in and included in
every wheel. The 3.0.32 schema is generated during release builds when its BBB
source checkout is available; `SBC_BBB_SCHEMA` and `SBC_BBB_VERSION` can select
another source schema for a custom build. The generated API reference and
typing signatures include both bundled action registries. Build source and
documentation before publishing:

```powershell
python -m unittest discover -s tests -q
sphinx-build -E -W -b html docs docs/_build/html
```

Project home: <https://github.com/BolinoIR/SmallBlueClient>
