"""Generate a compact BBB mutation registry from a source checkout.

Example::

    python tools/generate_action_registry.py \
        bigbluebutton-4.0.7/bbb-graphql-server/metadata/actions.graphql \
        --version 4.0.7 --output sbc/operations/actions_4_0_7.json

The generated registry is based on BBB's published GraphQL action SDL. The
HTML5 operation contracts override two action-SDL discrepancies:
``chatSetLastSeen`` has two optional arguments omitted by SDL, while
``userUnmuteRequestAnswer`` requires ``userId`` even though SDL marks it
optional.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


NAME = re.compile(r"[_A-Za-z][_0-9A-Za-z]*")
TYPE_REF = re.compile(r"(?:[_A-Za-z][_0-9A-Za-z]*!?|\[(?:[_A-Za-z][_0-9A-Za-z]*!?)]!?)")


def _matching_brace(source: str, opening: int) -> int:
    depth = 0
    for index in range(opening, len(source)):
        if source[index] == "{":
            depth += 1
        elif source[index] == "}":
            depth -= 1
            if depth == 0:
                return index
    raise ValueError("unclosed GraphQL definition")


def _matching_paren(source: str, opening: int) -> int:
    depth = 0
    for index in range(opening, len(source)):
        if source[index] == "(":
            depth += 1
        elif source[index] == ")":
            depth -= 1
            if depth == 0:
                return index
    raise ValueError("unclosed GraphQL argument list")


def _parse_arguments(source: str) -> list[dict[str, object]]:
    arguments: list[dict[str, object]] = []
    index = 0
    while index < len(source):
        while index < len(source) and (source[index].isspace() or source[index] == ","):
            index += 1
        if index >= len(source):
            break
        name_match = NAME.match(source, index)
        if not name_match:
            raise ValueError(f"unsupported GraphQL argument syntax near {source[index:index + 40]!r}")
        name = name_match.group()
        index = name_match.end()
        while index < len(source) and source[index].isspace():
            index += 1
        if index >= len(source) or source[index] != ":":
            raise ValueError(f"expected ':' after GraphQL argument {name}")
        index += 1
        while index < len(source) and source[index].isspace():
            index += 1
        type_match = TYPE_REF.match(source, index)
        if not type_match:
            raise ValueError(f"missing GraphQL type for argument {name}")
        type_ref = type_match.group()
        base_type = re.sub(r"[\[\]!]", "", type_ref)
        arguments.append({
            "name": name,
            "type": base_type,
            "graphqlType": type_ref,
            "required": type_ref.endswith("!"),
            "isList": type_ref.startswith("["),
        })
        index = type_match.end()
        while index < len(source) and source[index].isspace():
            index += 1
        if index < len(source) and source[index] not in ",":
            # Newline-delimited arguments do not need commas in GraphQL SDL.
            if NAME.match(source, index):
                continue
            raise ValueError(f"unsupported syntax after argument {name}: {source[index:index + 40]!r}")
    return arguments


def parse_mutations(source: str) -> list[dict[str, object]]:
    """Parse all top-level fields from repeated BBB ``type Mutation`` blocks."""
    mutations: dict[str, dict[str, object]] = {}
    for declaration in re.finditer(r"\btype\s+Mutation\s*\{", source):
        opening = source.find("{", declaration.start())
        body = source[opening + 1:_matching_brace(source, opening)]
        index = 0
        while index < len(body):
            while index < len(body) and (body[index].isspace() or body[index] == ","):
                index += 1
            if index >= len(body):
                break
            match = NAME.match(body, index)
            if not match:
                raise ValueError(f"unsupported mutation field syntax near {body[index:index + 40]!r}")
            name = match.group()
            index = match.end()
            while index < len(body) and body[index].isspace():
                index += 1
            args: list[dict[str, object]] = []
            if index < len(body) and body[index] == "(":
                end = _matching_paren(body, index)
                args = _parse_arguments(body[index + 1:end])
                index = end + 1
            while index < len(body) and body[index].isspace():
                index += 1
            if index >= len(body) or body[index] != ":":
                raise ValueError(f"expected return type after mutation {name}")
            index += 1
            while index < len(body) and body[index].isspace():
                index += 1
            result_match = TYPE_REF.match(body, index)
            if not result_match:
                raise ValueError(f"missing return type for mutation {name}")
            result_type = result_match.group()
            index = result_match.end()
            if name in mutations:
                raise ValueError(f"duplicate BBB mutation definition: {name}")
            mutations[name] = {"name": name, "arguments": args, "type": result_type}
    if not mutations:
        raise ValueError("no GraphQL Mutation definitions found")
    return list(mutations.values())


def generate(source: Path, output: Path, version: str) -> Path:
    mutations = parse_mutations(source.read_text(encoding="utf-8"))
    # Keep the effective HTML5 operation contracts where they are more
    # specific than the Hasura action SDL.
    for mutation in mutations:
        if mutation["name"] == "chatSetLastSeen" and not mutation["arguments"]:
            mutation["arguments"] = [
                {"name": "chatId", "type": "String", "graphqlType": "String", "required": False, "isList": False},
                {"name": "lastSeenAt", "type": "String", "graphqlType": "String", "required": False, "isList": False},
            ]
        elif mutation["name"] == "userUnmuteRequestAnswer":
            mutation["arguments"] = [
                {"name": "userId", "type": "String", "graphqlType": "String!", "required": True, "isList": False},
            ]
    payload = {"version": version, "source": source.name, "mutations": mutations}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--version", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    path = generate(args.source, args.output, args.version)
    print(path)


if __name__ == "__main__":
    main()
