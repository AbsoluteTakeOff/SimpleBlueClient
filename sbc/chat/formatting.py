"""Composable Markdown for BBB chat messages.

BBB applies its own safe CommonMark renderer. This helper only composes source
Markdown; it does not inject HTML or promise deployment-specific styling.
"""
from __future__ import annotations

import re
from collections.abc import Iterable


class ChatMarkdown:
    """Build a multi-block CommonMark message without hand-joining strings.

    Text-taking methods accept Markdown where that is useful. Use
    :meth:`code_block` for literal code, including snippets containing fence
    markers. ``build()`` returns the source text accepted by
    ``client.chat.send_markdown``.
    """

    def __init__(self) -> None:
        self._blocks: list[str] = []

    @staticmethod
    def _require_text(value: str, label: str = "text") -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label} must not be empty")
        return value.strip()

    def raw(self, markdown: str) -> "ChatMarkdown":
        """Append a raw Markdown block unchanged (apart from outer whitespace)."""
        self._blocks.append(self._require_text(markdown, "markdown"))
        return self

    def heading(self, text: str, *, level: int = 2) -> "ChatMarkdown":
        """Append a Markdown heading (levels 1 through 6)."""
        if not 1 <= level <= 6:
            raise ValueError("heading level must be between 1 and 6")
        value = self._require_text(text).replace("\r", " ").replace("\n", " ")
        self._blocks.append(f"{'#' * level} {value}")
        return self

    def paragraph(self, text: str) -> "ChatMarkdown":
        """Append a paragraph; inline Markdown remains enabled."""
        self._blocks.append(self._require_text(text))
        return self

    def quote(self, text: str) -> "ChatMarkdown":
        """Append a blockquote, preserving line breaks."""
        value = self._require_text(text)
        self._blocks.append("\n".join(f"> {line}" if line else ">" for line in value.splitlines()))
        return self

    def bullet_list(self, items: Iterable[str]) -> "ChatMarkdown":
        """Append a CommonMark unordered list."""
        values = [self._require_text(item, "list item") for item in items]
        if not values:
            raise ValueError("at least one list item is required")
        self._blocks.append("\n".join(f"- {value}" for value in values))
        return self

    def numbered_list(self, items: Iterable[str]) -> "ChatMarkdown":
        """Append a CommonMark ordered list."""
        values = [self._require_text(item, "list item") for item in items]
        if not values:
            raise ValueError("at least one list item is required")
        self._blocks.append("\n".join(f"{index}. {value}" for index, value in enumerate(values, 1)))
        return self

    def code_block(self, code: str, *, language: str = "") -> "ChatMarkdown":
        """Append a fenced code block with a fence longer than any in ``code``."""
        if not isinstance(code, str) or not code:
            raise ValueError("code must not be empty")
        if language and not re.fullmatch(r"[A-Za-z0-9_+.-]+", language):
            raise ValueError("language must be a plain Markdown info-string token")
        longest_run = max((len(run) for run in re.findall(r"`+", code)), default=0)
        fence = "`" * max(3, longest_run + 1)
        self._blocks.append(f"{fence}{language}\n{code.rstrip()}\n{fence}")
        return self

    def divider(self) -> "ChatMarkdown":
        """Append a thematic break."""
        self._blocks.append("---")
        return self

    def build(self) -> str:
        """Return the composed Markdown message."""
        return "\n\n".join(self._blocks)

    def __str__(self) -> str:
        return self.build()
