BBB compatibility
=================

.. list-table:: BBB source and catalog support
   :header-rows: 1

   * - BBB version
     - Catalog
     - Status
   * - 3.0.32
     - Release baseline for the bundled GraphQL catalog and source-backed client behavior
     - Supported baseline
   * - 2.7
     - Generate from a BBB 2.7 source checkout using ``SBC_BBB_SCHEMA``
     - Source-compatible catalog support
   * - Future versions
     - Generate from that release's ``bbb-graphql-schema.md``
     - Source-compatible catalog support

SBC's checked-in operations, subscriptions, and bundled schema catalog are based
on BBB 3.0.32. The catalog's ``3.0`` schema key is a major/minor identifier; it
does not identify the exact patch-level source baseline. Other BBB 3.0 patch
releases may work, but deployment-specific permissions, custom modifications,
and optional plugins still depend on the connected server.

When generating a catalog from another source checkout, it preserves every table
and scalar field present in that source schema.
