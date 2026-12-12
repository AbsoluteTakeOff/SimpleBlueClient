"""Publish a mutable text board as a BBB screen share that shows who is
currently speaking, with their live speech-to-text underneath.

Talking state still drives the header line(s) ("{name} در حال صحبت است").
On top of that, while at least one person is talking, a background thread
polls BBB's live-transcription captions (`client.captions.transcript()`) and
writes the most recent recognized line into the body, under the speaker
names. BBB's built-in STT already runs in whatever locale each speaker's
client is set to, so this is multi-language for free: `sbc.Caption.text`
comes back in whatever language was actually spoken, with no per-language
branching needed here (each row also carries `.locale`, in case you want to
tag or filter by language later). The board falls back to the idle text as
soon as everyone goes quiet.

Calling `client.captions.transcript()` from a background thread while
`client.run()` occupies the main thread is safe: `run()` opens its own
dedicated event-subscription WebSocket, entirely separate from the
connection `captions.transcript()` queries over, and `TextBoard.set_text()`
is guarded by its own internal lock -- it's built to be updated from
whatever thread or source you like.
"""
from pathlib import Path
import threading

import sbc

SESSION = Path(__file__).with_name("teacher.sbc")
IDLE_TEXT = "منتظر صحبت…"
TALKING_TEMPLATE = "{name} در حال صحبت است"
CAPTION_POLL_INTERVAL = 1.0  # seconds between transcript polls while someone talks


def latest_caption_text(client: sbc.SBCClient) -> str:
    """Return the text of the most recently recognized caption row, if any."""
    transcript = client.captions.transcript()  # list[sbc.Caption], newest last
    return transcript[-1].text if transcript else ""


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

        # Keyed by display name (sbc.User.name). Swap for user.id if your
        # deployment can have duplicate display names.
        talking: set[str] = set()
        caption_text = ""
        state_lock = threading.Lock()
        stop_polling_event = threading.Event()
        poll_thread: threading.Thread | None = None

        def refresh_board() -> None:
            with state_lock:
                if not talking:
                    board.set_text(IDLE_TEXT)
                    return
                names_line = "\n".join(
                    TALKING_TEMPLATE.format(name=name) for name in sorted(talking)
                )
                text = f"{names_line}\n\n{caption_text}" if caption_text else names_line
                board.set_text(text)

        def poll_captions() -> None:
            nonlocal caption_text
            while not stop_polling_event.wait(CAPTION_POLL_INTERVAL):
                text = latest_caption_text(client)
                with state_lock:
                    changed = bool(text) and text != caption_text
                    if changed:
                        caption_text = text
                if changed:
                    refresh_board()

        def start_caption_polling() -> None:
            nonlocal poll_thread
            if poll_thread is None or not poll_thread.is_alive():
                stop_polling_event.clear()
                poll_thread = threading.Thread(target=poll_captions, daemon=True)
                poll_thread.start()

        def stop_caption_polling() -> None:
            nonlocal caption_text
            stop_polling_event.set()
            with state_lock:
                caption_text = ""

        @client.on("user_talking")
        def on_user_talking(user: sbc.User) -> None:
            talking.add(user.name)
            start_caption_polling()
            refresh_board()

        @client.on("user_stopped_talking")
        def on_user_stopped_talking(user: sbc.User) -> None:
            talking.discard(user.name)
            if not talking:
                stop_caption_polling()
            refresh_board()

        @client.on("user_left")
        def on_user_left(user: sbc.User) -> None:
            # Don't keep crediting someone who left mid-sentence as "talking".
            talking.discard(user.name)
            if not talking:
                stop_caption_polling()
            refresh_board()

        print(
            "Visual screenshare started. Board shows who is talking plus a "
            "live transcript of their speech; press Ctrl+C to stop."
        )
        try:
            client.run()
        finally:
            stop_polling_event.set()
            client.screenshare.stop()


if __name__ == "__main__":
    main()
