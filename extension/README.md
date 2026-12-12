# SBC Session Extractor

This intentionally small Chrome extension is **not** an automation client. It
passively observes the active BigBlueButton page's real GraphQL WebSocket
connection, captures the authenticated connection payload and browser cookies,
and exports a portable `.sbc` file for the Python library.

## Current behavior

The exported participant identity now comes only from BBB's authenticated
`user_current` subscription row. Chat messages and the general participant
list are deliberately ignored for `user_name`, so the last chat author can no
longer replace the session owner's name. The popup asks for a meeting-tab
refresh when it detects an older injected observer, since the page-world
capture script is installed at document start.

Audio readiness now follows the BBB meeting's configured audio bridge. BBB
3.0 can use **LiveKit** instead of the legacy `bbb-webrtc-sfu` AudioBroker;
LiveKit sessions are validated from the observed LiveKit token and a
connected browser audio peer. BBB's `user_current.voice.joined` state is
recorded when available, but a missing/stale flag does not override an
established LiveKit audio transport. The
extractor also reads only the bridge identifiers from BBB's authenticated
`meetingStaticData` response, so it can distinguish those paths without
retaining the full settings response. TURN credentials remain mandatory for
the legacy BBB SFU path, but are not used as a false-negative gate once the
browser has established its LiveKit audio transport.

BBB 4.x also provides LiveKit memberships as `user_current.livekitRooms`;
the extractor selects only the `primary` room token. BBB's settings loader
passes a `URL` object to `fetch()` for `meetingStaticData`, so the observer
handles `URL`, `Request`, and string fetch inputs. After updating the unpacked
extension, an already-open meeting tab must be reloaded before the new
document-start observer can see those settings and current-user updates.

## Version 1.0.11

Captured BBB LiveKit ICE/TURN servers and the configured force-relay policy
are now available to SBC's native LiveKit receive connection. This mirrors
the ICE configuration BBB's HTML5 LiveKit room passes to its browser SDK.

## Version 1.0.10

Fixed the exported session identity: it is read only from BBB's
`user_current` subscription, not from chat authors or other participants.
Added observer-version checks so an already-open tab using the old capture
script is reported as stale instead of silently exporting an incorrect name.

## Version 1.0.9

The extractor now blocks exports until the active BBB tab has completed a
real listener or microphone connection. Before exporting, select **Listen
only** or **Microphone** in BBB and wait for BBB's headphone/microphone icon.
The extractor then requires all of the following browser-observed state:

- the BBB SFU WebSocket is open;
- BBB accepted the audio `start` request and sent `webRTCAudioSuccess`;
- the browser WebRTC audio peer is connected; and
- BBB has returned fresh TURN/ICE credentials.

This prevents exporting GraphQL-only sessions that cannot later establish the
Python media connection.

## Version 1.0.7

Exports now include the BBB screenshare bridge plus the source-defined SFU
screenshare media-server and bitrate settings. This allows the Python visual
screenshare framework to select the same BBB backend as the HTML5 client.

## Version 1.0.6

Exports now include BBB's configured SFU audio negotiation settings
(``fullAudioOffering`` and ``transparentListenOnly``) so the Python media
publisher can use the same source-defined SDP role as the HTML5 client.

## Version 1.0.5

Exports now always download as ``.sbc`` credential packages rather than JSON
documents. Each session includes the BBB HTML5 client's public
``bbb_webrtc_sfu`` settings snapshot, including the audio/listen-only/camera
media-server fields and the ICE/STUN configuration used by the Python media
client.

## Load locally

1. Open `chrome://extensions`.
2. Enable **Developer mode**.
3. Select **Load unpacked** and choose this `extension/` directory.
4. Join a BBB meeting and select **Listen only** or **Microphone**.
5. Wait until BBB displays the headphone or microphone icon.
6. Open the extractor popup and export the media-ready session.

The extension does not inject actions, modify media, start a bridge, or replay
GraphQL requests. Treat every exported `.sbc` file as a browser credential.
