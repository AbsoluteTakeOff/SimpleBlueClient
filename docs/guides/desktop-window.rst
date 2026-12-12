Desktop BBB interface integration
=================================

Status: under investigation; no desktop window is implemented yet.

Why bundling the BBB source is not enough
-----------------------------------------

The BBB HTML5 client source in this workspace is not a self-contained desktop
application. It is built for a deployed BBB server and depends on that server's
client configuration, GraphQL endpoint, HTTP/API routes, static assets, plugin
settings, and authenticated meeting state. Bundling source files into the SBC
Python wheel would not by itself produce a working GUI. A runnable local copy
would also need a compatible JavaScript build/runtime and deployment-specific
configuration, and would carry an additional large, versioned upstream client.

Avoiding duplicate session ownership
------------------------------------

An embedded HTML5 client and an SBC Python transport can each create
authenticated GraphQL and media sessions. If a deployment treats them as
duplicate clients for the same user, opening the window can replace or
disconnect SBC. BBB's upstream client does not expose a generic Python IPC
surface that transfers its active WebSocket/SFU ownership to SBC. A window
around the remote HTML5 page alone would therefore not satisfy the single-live-
client requirement.

Candidate architecture
----------------------

The next step is a deployment-tested proof of the connection lifecycle before
adding a public API. The target architecture should have exactly one BBB
connection owner and a local RPC boundary for commands/events:

* **HTML5-owned:** BBB's actual UI owns its GraphQL/media connections; a local
  desktop host forwards controller requests and events to Python.
* **SBC-owned:** Python retains its transport and renders a separate local
  status/control window. This is feasible as an SBC GUI but is not the BBB
  HTML5 interface requested.

If the HTML5-owned design cannot share its connection with Python, it requires
a deliberately integrated client fork or plugin/bridge built for a specific
BBB release. A separate WebView that simply opens the meeting is not a correct
implementation. The GUI work is deferred until the connection owner, browser
runtime, supported BBB versions, packaging footprint, and LGPL source/build
strategy are settled.

No BBB source is copied into SBC's Python package and no remote release or docs
site is changed by this investigation.
