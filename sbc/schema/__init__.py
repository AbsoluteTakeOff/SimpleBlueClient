"""Versioned, source-generated BBB GraphQL schema catalogs."""
from __future__ import annotations

import re
from enum import Enum
from pathlib import Path
from typing import Any, Mapping

from ..types import StringEnum


# A source checkout uses this small fallback until its release build generates
# ``_schema_generated.py``. Installed wheels always contain the full catalog.
_FALLBACK_TABLES = (
    "meeting", "user_current", "chat_message_private", "chat_message_public", "user",
    "pres_annotation_curr", "pres_annotation_history_curr", "user_camera", "breakoutRoom_user",
    "chat_user", "meeting_componentFlags", "pres_page", "pres_page_curr", "user_clientSettings",
    "user_voice", "meeting_lockSettings", "poll", "poll_option", "poll_response", "poll_user",
    "breakoutRoom", "timer", "pres_page_cursor", "pres_presentation", "caption_activeLocales",
    "meeting_usersPolicies", "chat", "pluginDataChannelEntry", "pluginDataChannelEntry_public",
    "user_connectionStatus", "current_time", "externalVideo", "layout", "meeting_breakoutPolicies",
    "meeting_group", "user_guest", "meeting_recording", "meeting_recordingPolicies", "meeting_voiceSettings",
    "user_typing_private", "user_typing_public", "pres_page_writers", "screenshare", "sharedNotes",
    "sharedNotes_session", "user_connectionStatusHistory", "user_connectionStatusReport", "user_reaction",
    "user_reaction_current", "user_welcomeMsgs", "meeting_clientSettings", "caption", "meeting_learningDashboard",
    "meeting_clientPluginSettings", "pollUserCurrent", "pres_presentation_uploadToken", "sharedNotes_diff",
    "user_metadata", "user_voice_activity", "notification", "user_transcriptionError", "plugin",
    "user_presenceLog", "breakoutRoom_createdLatest", "user_livekit", "user_session", "user_session_current",
)


def _parse_markdown(source: Path) -> dict[str, tuple[str, ...]]:
    current: str | None = None
    fields_section = False
    rows: dict[str, list[str]] = {}
    for line in source.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"^## Type: (?P<name>[^\s]+)\s*$", line)
        if heading:
            current = heading.group("name")
            rows[current] = []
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
        field = re.match(r"^- `(?P<field>[^`]+)`", line) if fields_section else None
        if field:
            rows[current].append(field.group("field"))
    return {name: tuple(values) for name, values in rows.items()}


def _parse_markdown_details(source: Path) -> tuple[dict[str, tuple[str, ...]], dict[str, tuple[str, ...]]]:
    fields: dict[str, list[str]] = {}
    relationships: dict[str, list[str]] = {}
    current: str | None = None
    section: str | None = None
    for line in source.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"^## Type: (?P<name>[^\s]+)\s*$", line)
        if heading:
            current = heading.group("name")
            fields[current] = []
            relationships[current] = []
            section = None
            continue
        if current is None:
            continue
        if line == "### Fields:":
            section = "fields"
        elif line == "### Relationships:":
            section = "relationships"
        elif line.startswith("### "):
            section = None
        elif section == "fields":
            field = re.match(r"^- `(?P<field>[^`]+)`", line)
            if field:
                fields[current].append(field.group("field"))
        elif section == "relationships":
            relation = re.match(r"^- `(?P<field>[^`]+):", line)
            if relation:
                relationships[current].append(relation.group("field"))
    return (
        {name: tuple(values) for name, values in fields.items()},
        {name: tuple(values) for name, values in relationships.items()},
    )

try:  # Present in a built wheel; absent in an unbuilt development checkout.
    from .. import _schema_generated as _generated_schema
    SCHEMA_VERSION = _generated_schema.SCHEMA_VERSION
    TABLE_FIELDS = _generated_schema.TABLE_FIELDS
    TABLES = _generated_schema.TABLES
    TABLE_RELATIONSHIPS = getattr(_generated_schema, "TABLE_RELATIONSHIPS", {})
    TABLE_RELATIONSHIP_TYPES = getattr(_generated_schema, "TABLE_RELATIONSHIP_TYPES", {})
except ImportError:
    SCHEMA_VERSION = "3.0"
    _checkout_source = Path(__file__).resolve().parent.parent / "bigbluebutton-3.0.32" / "bbb-graphql-server" / "bbb-graphql-schema.md"
    _checkout_catalog = _parse_markdown(_checkout_source) if _checkout_source.is_file() else {}
    TABLES = tuple(_checkout_catalog) or _FALLBACK_TABLES
    TABLE_FIELDS: Mapping[str, tuple[str, ...]] = _checkout_catalog or {name: () for name in TABLES}
    TABLE_RELATIONSHIPS: Mapping[str, tuple[str, ...]] = {}
    TABLE_RELATIONSHIP_TYPES: Mapping[str, Mapping[str, str]] = {}

BBB_TABLE_NAMES = tuple(TABLES)


def _snake_case(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


BBBTable = Enum(
    "BBBTable",
    {re.sub(r"[^A-Z0-9]+", "_", name.upper()): name for name in BBB_TABLE_NAMES},
    type=StringEnum,
    module=__name__,
)

# Prefix generated table events so they never collide with high-level events.
TABLE_EVENTS = tuple(f"table_{_snake_case(name)}_changed" for name in BBB_TABLE_NAMES)


class SchemaCatalog:
    """A BBB-versioned schema type catalog and root-table subscription builder."""

    def __init__(self, *, version: str = SCHEMA_VERSION, tables: tuple[str, ...] = BBB_TABLE_NAMES,
                 fields: Mapping[str, tuple[str, ...]] = TABLE_FIELDS,
                 relationships: Mapping[str, tuple[str, ...]] = TABLE_RELATIONSHIPS,
                 relationship_types: Mapping[str, Mapping[str, str]] = TABLE_RELATIONSHIP_TYPES,
                 types: tuple[str, ...] | None = None) -> None:
        self.version = version
        # ``tables`` are the exposed root objects that can be subscribed to;
        # ``type_names`` also includes nested-only helper objects/views.
        self.table_names = tuple(tables)
        self.type_names = tuple(types or tables)
        self._fields = {name: tuple(fields.get(name, ())) for name in self.type_names}
        self._relationships = {
            name: tuple(relationships.get(name, ())) for name in self.type_names
        }
        self._relationship_types = {
            name: dict(relationship_types.get(name, {})) for name in self.type_names
        }
        self.tables = BBBTable if self.table_names == BBB_TABLE_NAMES else tuple(self.table_names)

    @classmethod
    def from_markdown(cls, source: str | Path, *, version: str) -> "SchemaCatalog":
        """Load BBB 2.7, 3.0, or a future schema directly from its source file."""
        parsed, relationships = _parse_markdown_details(Path(source))
        if not parsed:
            raise ValueError(f"no BBB GraphQL types found in {source}")
        # Relationship target names are exposed in the markdown's rendered
        # links; collect them independently so non-root nested types stay
        # discoverable even when they are not subscription roots themselves.
        relationship_types: dict[str, dict[str, str]] = {}
        current: str | None = None
        in_relationships = False
        for line in Path(source).read_text(encoding="utf-8").splitlines():
            heading = re.match(r"^## Type: (?P<name>[^\s]+)\s*$", line)
            if heading:
                current = heading.group("name")
                relationship_types[current] = {}
                in_relationships = False
                continue
            if current is None:
                continue
            if line == "### Relationships:":
                in_relationships = True
                continue
            if line.startswith("### "):
                in_relationships = False
                continue
            if in_relationships:
                match = re.match(r"^- `(?P<field>[^`]+):", line)
                if match:
                    target = re.search(r"\[Type (?P<target>[^\]]+)\]", line)
                    if not target:
                        target = re.search(r"\*\*Type (?P<target>[^*]+)\*\*", line)
                    if target:
                        relationship_types[current][match.group("field")] = target.group("target")
        return cls(version=version, tables=tuple(parsed), fields=parsed,
                   relationships=relationships, relationship_types=relationship_types)

    def fields(self, table: BBBTable | str) -> tuple[str, ...]:
        table_name = self._type_name(table)
        return self._fields[table_name]

    def relationships(self, table: BBBTable | str) -> tuple[str, ...]:
        """Return source-schema relationship fields for a table or nested type."""
        return self._relationships[self._type_name(table)]

    def relationship_type(self, table: BBBTable | str, relationship: str) -> str | None:
        """Return the source-schema result type for a relationship field."""
        return self._relationship_types[self._type_name(table)].get(relationship)

    def selectable_fields(self, table: BBBTable | str) -> tuple[str, ...]:
        """Return scalar fields and relationships declared by the source schema.

        Relationship fields still need nested selections in GraphQL; this
        method is a catalog/introspection aid, not a ready-made selection set.
        """
        table_name = self._type_name(table)
        return self._fields[table_name] + self._relationships[table_name]

    def default_selection(self, table: BBBTable | str) -> str:
        fields = self.fields(table)
        if not fields:
            raise ValueError(
                f"{self._type_name(table)!r} has no generated field data in this source checkout; "
                "pass fields explicitly or build/install the package"
            )
        return " ".join(fields)

    def subscription(self, table: BBBTable | str, fields: str | None = None, *, name: str = "SBCStream", arguments: str = "") -> str:
        table_name = self._table_name(table)
        selection = fields.strip() if fields else self.default_selection(table_name)
        if not selection:
            raise ValueError("subscription fields cannot be empty")
        args = f"({arguments})" if arguments.strip() else ""
        return f"subscription {name}{{{table_name}{args}{{{selection}}}}}"

    def watch(self, client: Any, table: BBBTable | str, fields: str | None, handler, *, name: str = "SBCStream", arguments: str = "", variables: dict[str, Any] | None = None) -> None:
        client.watch(self.subscription(table, fields, name=name, arguments=arguments), handler, variables=variables)

    def event_name(self, table: BBBTable | str) -> str:
        return f"table_{_snake_case(self._table_name(table))}_changed"

    def watch_event(self, client: Any, table: BBBTable | str, fields: str | None = None, *, event: str | None = None, name: str = "SBCStream", arguments: str = "", variables: dict[str, Any] | None = None) -> str:
        """Subscribe to a table and emit a generated ``table_*_changed`` event."""
        table_name = self._table_name(table)
        event = event or self.event_name(table_name)

        def dispatch(data: dict[str, Any]) -> None:
            client.emit(event, data.get(table_name, []))

        self.watch(client, table_name, fields, dispatch, name=name, arguments=arguments, variables=variables)
        return event

    def _table_name(self, table: BBBTable | str) -> str:
        table_name = table.value if isinstance(table, Enum) else str(table)
        if table_name not in self.table_names:
            raise ValueError(f"{table_name!r} is not in BBB {self.version}'s source schema")
        return table_name

    def _type_name(self, table: BBBTable | str) -> str:
        type_name = table.value if isinstance(table, Enum) else str(table)
        if type_name not in self.type_names:
            raise ValueError(f"{type_name!r} is not in BBB {self.version}'s source schema")
        return type_name


class SchemaCatalogs:
    """Registry for bundled and caller-provided BBB schema versions."""

    def __init__(self) -> None:
        default_catalog = SchemaCatalog()
        self._catalogs: dict[str, SchemaCatalog] = {SCHEMA_VERSION: default_catalog}
        if SCHEMA_VERSION.startswith("3."):
            self._catalogs["3.0.32"] = default_catalog
        try:
            from .. import _schema_generated_4_0_7 as generated_4_0_7
        except ImportError:
            generated_4_0_7 = None
        if generated_4_0_7 is not None:
            self._catalogs[generated_4_0_7.SCHEMA_VERSION] = SchemaCatalog(
                version=generated_4_0_7.SCHEMA_VERSION,
                tables=generated_4_0_7.TABLES,
                types=getattr(generated_4_0_7, "TYPES", generated_4_0_7.TABLES),
                fields=generated_4_0_7.TABLE_FIELDS,
                relationships=generated_4_0_7.TABLE_RELATIONSHIPS,
                relationship_types=generated_4_0_7.TABLE_RELATIONSHIP_TYPES,
            )

    def get(self, version: str = SCHEMA_VERSION) -> SchemaCatalog:
        version = {"4": "4.0.7", "4.0": "4.0.7", "3": "3.0.32", "3.0": "3.0.32"}.get(
            version.strip().lower(), version.strip()
        )
        try:
            return self._catalogs[version]
        except KeyError as exc:
            raise KeyError(
                f"BBB schema {version!r} is not loaded; bundled versions: "
                f"{', '.join(self.versions)}. Load another source with catalogs.load(...)."
            ) from exc

    def load(self, source: str | Path, *, version: str) -> SchemaCatalog:
        catalog = SchemaCatalog.from_markdown(source, version=version)
        self._catalogs[version] = catalog
        return catalog

    @property
    def versions(self) -> tuple[str, ...]:
        return tuple(self._catalogs)


schema = SchemaCatalog()
catalogs = SchemaCatalogs()
