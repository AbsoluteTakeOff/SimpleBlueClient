BBB compatibility
=================

.. list-table:: BBB runtime and schema compatibility
   :header-rows: 1

   * - BBB version
     - Coverage
     - Status
   * - 4.0.7
     - LiveKit-aware session extraction and native LiveKit receive using the primary room token and captured ICE/TURN policy
     - Supported for these media/session features; full GraphQL action coverage is not claimed
   * - 3.0.32
     - Baseline for the bundled GraphQL schema, subscriptions, and mutation/action registry
     - Supported baseline
   * - 2.7
     - Load a catalog from a BBB 2.7 source checkout using ``catalogs.load(...)``
     - Source-schema catalog support
   * - Other versions
     - Load a catalog from that release's ``bbb-graphql-schema.md`` using ``catalogs.load(...)``
     - Source-schema catalog support

Yes, SBC includes BBB 4.0.7-specific handling for the LiveKit media path:
the extractor reads the configured audio bridge, selects the primary
``user_current.livekitRooms`` membership, captures BBB's ICE/TURN settings and
``forceRelay`` policy, and the Python client uses that configuration for its
receive-only LiveKit connection. The legacy BBB WebRTC SFU listener remains a
separate path.

This does not mean every BBB 4.0.7 GraphQL operation is covered. SBC's checked-in
mutation/action registry, subscriptions, and bundled schema are based on BBB
3.0.32. For APIs that need a 4.0.7 schema catalog, load the source schema
explicitly::

   catalog = sbc.catalogs.load(
       "path/to/bigbluebutton-4.0.7/bbb-graphql-server/bbb-graphql-schema.md",
       version="4.0.7",
   )

This provides source-derived table/field catalog and subscription-building
support; it does not regenerate SBC's mutation registry or promise deployment-
specific permissions, custom modifications, and optional plugin support.

When loading a catalog from another source checkout, SBC preserves the tables
and scalar fields parsed from that source schema.
