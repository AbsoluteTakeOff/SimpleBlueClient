Chat formatting and custom emoji
================================

BBB's chat APIs accept a Markdown source string. SBC forwards that source
unchanged; BBB renders it with its server-side safe CommonMark renderer.
This means formatting is possible, but chat messages cannot inject arbitrary
HTML, CSS, JavaScript, or custom message layouts into the BBB interface.

Compose a message
-----------------

Use ``client.chat.markdown()`` to compose common blocks without hand-joining
strings. ``ChatMarkdown`` is a source formatter, not an HTML renderer:

.. code-block:: python

   import sbc

   with sbc.client("teacher.sbc") as client:
       message = (
           client.chat.markdown()
           .heading("Class update", level=2)
           .paragraph("**The next activity** starts in five minutes.")
           .quote("لطفاً تمرین را ارسال کنید")
           .bullet_list(["A link: https://example.org", "A symbol: 🛰️"])
           .code_block("print('hello')", language="python")
           .build()
       )
       client.chat.send_markdown(message)

You can also pass a Markdown string directly to ``send``. ``send_markdown``
names the format explicitly and preserves the supplied source text. For an
existing message, ``edit_markdown`` follows the same BBB rendering rules.
Replies can be combined with either send method by setting ``reply_to``.

The fluent builder offers ``heading``, ``paragraph``, ``quote``,
``bullet_list``, ``numbered_list``, ``code_block``, ``divider``, and ``raw``.
The ``code_block`` helper chooses a fence longer than any run of backticks in
the source code. Text methods support Unicode, including Persian and other RTL
scripts; final line layout and font shaping remain the responsibility of BBB
and each receiving client's fonts.

BBB 3.0 source behavior and limits
----------------------------------

The bundled BBB source renders chat text using ``MarkdownUtil.markdownToSafeHtml``
in ``akka-bbb-apps``. It escapes raw HTML, sanitizes link URLs, and omits images
unless the deployment enables ``public.chat.markdownImageAllowed``. The
renderer is CommonMark-based; GitHub-flavored extensions such as tables or
strikethrough are not guaranteed. The server caps Markdown input at 5,000
characters. A deployment can also disable chat or message reactions, and can
apply role and user-lock permissions.

Example commands and the BBB screen's layout/theme are not customizable through
message Markdown. Prefer standard Markdown and Unicode text over raw HTML;
unsupported syntax may be escaped, ignored, or rendered as ordinary text.

Custom emoji
------------

BBB's GraphQL schema accepts a string for message reactions and user reaction
emojis. SBC therefore accepts arbitrary non-empty Unicode strings:

.. code-block:: python

   client.chat.react(chat_id, message_id, "🧭")
   client.reactions.set("🛰️")
   client.reactions.set_status("🪻")

These are not new server-installed assets. Rendering depends on BBB's client,
the browser's emoji support, meeting settings, and permissions. The stock
user-reaction picker is populated from deployment configuration, so sending a
custom value from SBC does not add a new button to that picker. The API does
not promise support for custom image files, animated emoji, arbitrary stickers,
or new reaction-picker entries.

Run the complete example with a session file and optionally react to a known
message:

.. code-block:: console

   python examples/custom_chat_content.py teacher.sbc
   python examples/custom_chat_content.py teacher.sbc --chat-id MAIN-PUBLIC-GROUP-CHAT --message-id MESSAGE_ID

The sample sends a public message and changes the current user's reaction and
emoji status. Use an authorized test meeting when trying it.
