BBB compatibility
=================

.. list-table:: BBB runtime and schema compatibility
   :header-rows: 1

   * - BBB version
     - Coverage
     - Status
   * - 4.0.7
     - Bundled 64 root tables plus 85 source-defined GraphQL types/fields/relationships, all 113 source-defined mutations, version-aware built-in subscriptions/controllers, and LiveKit session/media support
     - Supported baseline
   * - 3.0.32
     - Bundled schema and action registry, built-in event streams, and high-level controllers
     - Supported baseline
   * - 2.7
     - Load a catalog from a BBB 2.7 source checkout using ``catalogs.load(...)``
     - Source-schema catalog support
   * - Other versions
     - Load a catalog from that release's ``bbb-graphql-schema.md`` using ``catalogs.load(...)``
     - Source-schema catalog support

SBC bundles source-derived GraphQL coverage for BBB 4.0.7 as well as the older
3.0.32 baseline. The 4.0.7 catalog combines that release's
``bbb-graphql-schema.md`` with Hasura table metadata, including 64 subscription
root tables and all 85 table/view/helper types, their scalar fields, and their
relationships. Nested-only types can be inspected with ``catalog.fields`` and
``catalog.relationships`` but cannot be used as root subscriptions. The 4.0.7
action registry is generated from BBB's
``metadata/actions.graphql`` and includes all 113 mutations in that source
(with the HTML5 operation contracts used where the SDL omits arguments).

Select the deployment version when creating a client; the session extractor
stores it automatically when BBB exposes it in its runtime settings::

   client = sbc.client("teacher.sbc", bbb_version="4.0.7")
   client.actions.chatSetPinned(chatId="chat-id", messageId="message-id", pinned=True)

The same selection works for ``sbc.async_client``. Existing ``client.actions``
camelCase and snake_case methods are generated from the selected registry.
Controller mappings account for the 4.0.7 changes to breakout duration/time,
lock presenter policy, speech options, presentation export, and transcript
submission. 4.0.7-only actions (for example chat pinning and breakout-room
moderation requests) are exposed through the generic registry and relevant
controllers.

Use the bundled 4.0.7 catalog for complete table subscriptions, including
tables added in 4.x::

   catalog = sbc.catalogs.get("4.0.7")
   print(catalog.fields("user_livekit_room"))
   client.watch_table("user_livekit_room", "roomName purpose")

Custom GraphQL queries and subscriptions remain available through
``client.graphql`` and ``client.watch``. The packaged catalog describes BBB's
upstream 4.0.7 source; deployment-specific permissions, custom schema changes,
and optional plugin actions still depend on the connected server.

SBC also includes BBB 4.0.7-specific handling for the LiveKit media path:
the extractor reads the configured audio bridge, selects the primary
``user_current.livekitRooms`` membership, captures BBB's ICE/TURN settings and
``forceRelay`` policy, and the Python client uses that configuration for its
receive-only LiveKit connection. The legacy BBB WebRTC SFU listener remains a
separate path.
