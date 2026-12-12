Controllers
===========

SBC uses named, typed controllers instead of raw GraphQL strings.

.. code-block:: python

   client.reactions.set(sbc.Reaction.RAISE_HAND)
   client.screenshare.set_as_content(True)
   board = client.screenshare.textboard("Ready", title="Status")
   client.screenshare.start(board)
   board.set_text("Updated without restarting the share")
   messages = client.chat.public_history()
   private_messages = client.chat.private_history()
   client.chat.delete(messages[0].chat_id, messages[0].id)

   presentations = client.presentations.list()
   client.presentations.export(
       presentations[0].id,
       file_state_type=sbc.PresentationFileState.CONVERTED,
   )
   client.plugins.listen(print, plugin="my-plugin")

Read APIs include polls, breakouts, cameras, recordings, guests, captions, and
whiteboard annotations. ``client.actions`` and ``client.mutation`` expose the
complete mutation registry for the selected BBB version: 109 actions for the
3.0.32 baseline and 113 for BBB 4.0.7. See :doc:`compatibility` for version
selection and controller argument differences.
