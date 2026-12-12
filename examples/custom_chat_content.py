"""Send source-supported Markdown and custom Unicode emoji to BBB chat.

Run with a private ``.sbc`` session file. A custom message reaction can be sent
to an existing message by supplying both ``--chat-id`` and ``--message-id``.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import sbc


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path, help="private SBC session exported by the extension")
    parser.add_argument("--chat-id", help="existing public/private BBB chat id for a message reaction")
    parser.add_argument("--message-id", help="existing chat message id for a message reaction")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if bool(args.chat_id) != bool(args.message_id):
        raise SystemExit("--chat-id and --message-id must be supplied together")

    with sbc.client(args.session) as client:
        announcement = (
            client.chat.markdown()
            .heading("Live meeting update", level=2)
            .paragraph("**Status:** ready — SBC can send CommonMark without HTML.")
            .quote("پیام فارسی با جهت راست‌به‌چپ\nThis line remains part of the same quote.")
            .bullet_list(["Unicode: 🛰️ 🌱", "Inline code: `client.chat.send_markdown(...)`"])
            .code_block("print('Hello, BBB!')", language="python")
            .build()
        )
        client.chat.send_markdown(announcement)

        # Custom native emoji strings are sent directly through BBB's
        # reaction/status GraphQL actions. UI display depends on the client.
        client.reactions.set("🛰️")
        client.reactions.set_status("🪻")
        if args.chat_id and args.message_id:
            client.chat.react(args.chat_id, args.message_id, "🧭")

        print("Sent a Markdown chat message and custom emoji status/reaction.")


if __name__ == "__main__":
    main()
