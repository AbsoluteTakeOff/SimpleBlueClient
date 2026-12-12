"""Publish a mutable text board as a BBB screen share that shows who is
currently speaking.

The board's update source here is live talking state rather than chat
commands: it lists whoever is talking right now (one name or several,
formatted as "{name} در حال صحبت است"), and falls back to the idle text as
soon as everyone goes quiet. Swap this event wiring for chat commands, a web
API, timers, or anything else, same as the other examples in this set.
"""
from pathlib import Path

import sbc

SESSION = Path(__file__).with_name("teacher.sbc")
IDLE_TEXT = "منتظر صحبت…"
TALKING_TEMPLATE = "{name} در حال صحبت است"


def main() -> None:
    with sbc.client(SESSION) as client:
        board = client.screenshare.textboard(
            IDLE_TEXT,
            title="در حال صحبت",
            width=1280,
            height=720,
            language="fa",
        )
        client.screenshare.start(board)

        # Keyed by display name (confirmed attribute: user.name). Using the
        # name itself as the key avoids guessing at an id field on sbc.User;
        # switch to user.id here if your BBB deployment has duplicate names.
        talking: set[str] = set()

        def refresh_board() -> None:
            if not talking:
                board.set_text(IDLE_TEXT)
                return
            board.set_text(
                "\n".join(TALKING_TEMPLATE.format(name=name) for name in sorted(talking))
            )

        @client.on("user_talking")
        def on_user_talking(user: sbc.User) -> None:
            talking.add(user.name)
            refresh_board()

        @client.on("user_stopped_talking")
        def on_user_stopped_talking(user: sbc.User) -> None:
            talking.discard(user.name)
            refresh_board()

        @client.on("user_left")
        def on_user_left(user: sbc.User) -> None:
            # Don't keep crediting someone who left mid-sentence as "talking".
            talking.discard(user.name)
            refresh_board()

        print(
            "Visual screenshare started. Board text updates to show whoever "
            "is currently talking; press Ctrl+C to stop."
        )
        try:
            client.run()
        finally:
            client.screenshare.stop()


if __name__ == "__main__":
    main()
