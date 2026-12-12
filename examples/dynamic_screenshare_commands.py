"""Publish a mutable text board as a BBB screen share, driven by chat commands.

Chat commands (typed by anyone in the BBB meeting chat):

    !changetext <text>   Update the board's text.
    !stopboard            Stop the screen share.
    !startboard            Resume the screen share (only needed after a stop;
                            no need to run this when the bot first joins).

This replaces the original ``input()`` loop with an SBC event handler on
``chat_message``, then hands control to ``client.run()`` so SBC's event loop
(and its automatic reconnects) drive the bot instead of a blocking prompt.
"""
from pathlib import Path

import sbc

SESSION = Path(__file__).with_name("teacher.sbc")
COMMAND_PREFIX = "!"


def main() -> None:
    with sbc.client(SESSION) as client:
        board = client.screenshare.textboard(
            "Waiting for updates",
            title="Textboard",
            width=1280,
            height=720,
            language="en",
        )
        client.screenshare.start(board)
        board_live = True

        print(
            "Visual screenshare started. Listening for !changetext, "
            "!stopboard, and !startboard in chat. Ctrl+C to quit."
        )

        @client.on("chat_message")
        def handle_chat(message: sbc.ChatMessage) -> None:
            nonlocal board_live

            text = message.text.strip()
            if not text.startswith(COMMAND_PREFIX):
                return

            command, _, argument = text[1:].partition(" ")
            command = command.strip().lower()
            argument = argument.strip()

            if command == "changetext":
                if not argument:
                    client.chat.send("Usage: !changetext <text>")
                    return
                board.set_text(argument)

            elif command == "stopboard":
                if board_live:
                    client.screenshare.stop()
                    board_live = False
                else:
                    client.chat.send("Board is already stopped.")

            elif command == "startboard":
                if board_live:
                    client.chat.send("Board is already running.")
                else:
                    client.screenshare.start(board)
                    board_live = True

        try:
            client.run()
        finally:
            if board_live:
                client.screenshare.stop()


if __name__ == "__main__":
    main()
