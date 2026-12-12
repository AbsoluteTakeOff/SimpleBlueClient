"""Generate SBC's embedded versioned GraphQL catalog from BBB source.

This script uses BBB's ``bbb-graphql-schema.md`` and can optionally merge the
Hasura table metadata to include nested helper types that are not exposed as
root subscription tables. It can generate a catalog for an older or future
BBB checkout:

    python tools/generate_schema_catalog.py path/to/bbb-graphql-schema.md \
        --version 2.7 --output sbc/_schema_generated_2_7.py

For complete table/type metadata, pass its ``tables`` directory with
``--metadata-dir`` (this mode requires PyYAML):

    python tools/generate_schema_catalog.py path/to/bbb-graphql-schema.md \
        --metadata-dir path/to/metadata/databases/BigBlueButton/tables \
        --version 4.0.7 --output sbc/_schema_generated_4_0_7.py
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path


TYPE_HEADING = re.compile(r"^## Type: (?P<name>[^\s]+)\s*$")
FIELD = re.compile(r"^- `(?P<field>[^`]+)`")


def snake_case(value: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", value).lower()


def class_name(table: str) -> str:
    return "".join(part.capitalize() for part in re.split(r"[^A-Za-z0-9]+", snake_case(table)) if part) + "Row"


def parse_schema(source: Path) -> dict[str, tuple[str, ...]]:
    """Return BBB table names mapped to their scalar source-schema fields."""
    tables: dict[str, list[str]] = {}
    current: str | None = None
    fields_section = False
    for line in source.read_text(encoding="utf-8").splitlines():
        heading = TYPE_HEADING.match(line)
        if heading:
            current = heading.group("name")
            tables[current] = []
            fields_section = False
            continue
        if current is None:
            continue
        if line == "### Fields:":
            fields_section = True
            continue
        if line.startswith("### "):
            fields_section = False
            continue
        if fields_section and (field := FIELD.match(line)):
            tables[current].append(field.group("field"))
    return {name: tuple(fields) for name, fields in tables.items()}


def parse_schema_details(source: Path) -> tuple[
    dict[str, tuple[str, ...]], dict[str, tuple[str, ...]], dict[str, dict[str, str]],
]:
    """Return scalar fields and root relationship names for each BBB table."""
    fields: dict[str, list[str]] = {}
    relationships: dict[str, list[str]] = {}
    relationship_types: dict[str, dict[str, str]] = {}
    current: str | None = None
    section: str | None = None
    for line in source.read_text(encoding="utf-8").splitlines():
        heading = TYPE_HEADING.match(line)
        if heading:
            current = heading.group("name")
            fields[current] = []
            relationships[current] = []
            relationship_types[current] = {}
            section = None
            continue
        if current is None:
            continue
        if line == "### Fields:":
            section = "fields"
            continue
        if line == "### Relationships:":
            section = "relationships"
            continue
        if line.startswith("### "):
            section = None
            continue
        if section == "fields" and (match := FIELD.match(line)):
            fields[current].append(match.group("field"))
        elif section == "relationships":
            # Only top-level (unindented) relation declarations are part of
            # the table contract; nested child-field examples are not.
            match = re.match(r"^- `(?P<field>[^`]+):", line)
            if match:
                field = match.group("field")
                relationships[current].append(field)
                target = re.search(r"\[Type (?P<target>[^\]]+)\]", line)
                if target:
                    relationship_types[current][field] = target.group("target")
                else:
                    target = re.search(r"\*\*Type (?P<target>[^*]+)\*\*", line)
                    if target:
                        relationship_types[current][field] = target.group("target")
    return (
        {name: tuple(values) for name, values in fields.items()},
        {name: tuple(values) for name, values in relationships.items()},
        relationship_types,
    )


def merge_hasura_metadata(
    metadata_dir: Path,
    root_tables: tuple[str, ...],
    fields: dict[str, tuple[str, ...]],
    relationships: dict[str, tuple[str, ...]],
    relationship_types: dict[str, dict[str, str]],
) -> tuple[tuple[str, ...], dict[str, tuple[str, ...]],
           dict[str, tuple[str, ...]], dict[str, dict[str, str]]]:
    """Merge Hasura view/table metadata, including non-root relationship types.

    The BBB markdown catalog intentionally focuses on selectable tables. Hasura
    metadata also contains nested views such as ``breakoutRoom_user_summary``;
    merging those definitions makes the generated type catalog exhaustive while
    keeping ``root_tables`` restricted to actual GraphQL table subscriptions.
    """
    try:
        import yaml
    except ImportError as exc:  # pragma: no cover - tool-only optional dependency
        raise RuntimeError("--metadata-dir requires PyYAML: install it with `pip install PyYAML`") from exc

    documents: list[tuple[str, dict]] = []
    physical_to_graphql: dict[str, str] = {}
    for path in sorted(metadata_dir.glob("*.yaml")):
        loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(loaded, dict) or not isinstance(loaded.get("table"), dict):
            continue
        table = loaded["table"]
        config = loaded.get("configuration") or {}
        type_name = config.get("custom_name") or table.get("name")
        physical_name = table.get("name")
        if not type_name or not physical_name:
            continue
        documents.append((str(type_name), loaded))
        physical_to_graphql[str(physical_name)] = str(type_name)

    all_types = list(dict.fromkeys([*root_tables, *(name for name, _ in documents)]))
    all_fields = {name: list(fields.get(name, ())) for name in all_types}
    all_relationships = {name: list(relationships.get(name, ())) for name in all_types}
    all_relationship_types = {
        name: dict(relationship_types.get(name, {})) for name in all_types
    }

    for type_name, document in documents:
        for permission in document.get("select_permissions") or ():
            columns = (permission.get("permission") or {}).get("columns") or ()
            if isinstance(columns, list):
                for column in columns:
                    if column != "*" and column not in all_fields[type_name]:
                        all_fields[type_name].append(str(column))

        for key in ("object_relationships", "array_relationships"):
            for relation in document.get(key) or ():
                relation_name = relation.get("name")
                if not relation_name:
                    continue
                if relation_name not in all_relationships[type_name]:
                    all_relationships[type_name].append(str(relation_name))
                using = relation.get("using") or {}
                remote = (using.get("manual_configuration") or {}).get("remote_table") or {}
                physical_target = remote.get("name")
                if physical_target:
                    target = physical_to_graphql.get(str(physical_target), str(physical_target))
                    all_relationship_types[type_name][str(relation_name)] = target

    return (
        tuple(all_types),
        {name: tuple(values) for name, values in all_fields.items()},
        {name: tuple(values) for name, values in all_relationships.items()},
        all_relationship_types,
    )


def render(version: str, tables: dict[str, tuple[str, ...]], source_name: str,
           relationships: dict[str, tuple[str, ...]] | None = None,
           relationship_types: dict[str, dict[str, str]] | None = None,
           types: tuple[str, ...] | None = None,
           root_tables: tuple[str, ...] | None = None) -> str:
    all_types = types or tuple(tables)
    root_names = root_tables or tuple(tables)
    rows: list[str] = [
        '"""Generated from BigBlueButton GraphQL schema source; do not edit by hand."""',
        "from __future__ import annotations",
        "from typing import Any, NotRequired, TypedDict",
        "",
        f'SCHEMA_VERSION = {version!r}',
        f'SOURCE_FILE = {source_name!r}',
        f"TABLES = {root_names!r}",
        f"TYPES = {all_types!r}",
        f"TABLE_RELATIONSHIPS = {relationships or {name: () for name in tables}!r}",
        f"TABLE_RELATIONSHIP_TYPES = {relationship_types or {name: {} for name in tables}!r}",
        "TABLE_FIELDS = {",
    ]
    rows.extend(f"    {name!r}: {fields!r}," for name, fields in tables.items())
    rows.extend(["}", f"TABLE_EVENTS = {tuple(f'table_{snake_case(name)}_changed' for name in root_names)!r}", ""])
    for table in all_types:
        fields = tables.get(table, ())
        rows.append(f"class {class_name(table)}(TypedDict, total=False):")
        if fields:
            rows.extend(f"    {snake_case(field)}: NotRequired[Any]" for field in fields)
        else:
            rows.append("    _empty: NotRequired[Any]")
        rows.append("")
    rows.append("TABLE_MODELS = {")
    rows.extend(f"    {table!r}: {class_name(table)}," for table in all_types)
    rows.extend(["}", ""])
    return "\n".join(rows)


def generate(source: Path, output: Path, version: str,
             metadata_dir: Path | None = None) -> Path:
    tables, relationships, relationship_types = parse_schema_details(source)
    if not tables:
        raise ValueError(f"no BBB GraphQL types found in {source}")
    root_tables = tuple(tables)
    all_types = root_tables
    if metadata_dir is not None:
        all_types, tables, relationships, relationship_types = merge_hasura_metadata(
            metadata_dir, root_tables, tables, relationships, relationship_types,
        )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(
        version, tables, source.name, relationships, relationship_types, all_types,
        root_tables,
    ), encoding="utf-8")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--version", required=True, help="BBB major/minor version, e.g. 2.7 or 3.0")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--metadata-dir", type=Path,
                        help="optional Hasura tables directory for nested types and relationship coverage")
    args = parser.parse_args()
    print(generate(args.source, args.output, args.version, args.metadata_dir))


if __name__ == "__main__":
    main()
