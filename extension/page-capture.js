// Page-world passive observer for BigBlueButton's GraphQL connection. The
// values saved below are observed from BBB's own websocket messages, not
// inferred operation names and never replayed by the extension.
(() => {
  if (window.__SBC_SESSION_EXTRACTOR__) return;
  window.__SBC_SESSION_EXTRACTOR__ = true;
  const CAPTURE_OBSERVER_VERSION = 4;

  const state = {
    detected: false,
    websocketUrl: null,
    protocol: "graphql-transport-ws",
    connectionPayload: {},
    currentUser: {},
    livekit: { peerConnectionState: "new", iceConnectionState: "new" },
    meeting: {},
    // Ephemeral credentials observed from BBB's own STUN/TURN fetch. They
    // are required by content media on deployments which do not permit
    // private host ICE candidates to reach the SFU.
    iceServers: null,
    // Export eligibility is based on browser-observed BBB media state, not
    // merely on the GraphQL session. A GraphQL-only export cannot reliably
    // create an SFU listener or microphone later in Python.
    sfu: {
      observed: false,
      socketOpen: false,
      startRequested: false,
      startAccepted: false,
      audioSuccess: false,
      audioMode: null,
      peerConnectionState: "new",
      iceConnectionState: "new",
      lastError: null,
    },
  };
  const bbbWords = /\b(meeting|user|chat|voice|presentation|breakoutRoom|screenshare)\b/gi;
  const observedPeerUpdates = new Set();

  const clone = (value) => JSON.parse(JSON.stringify(value));
  const notify = () => window.postMessage({ type: "SBC_PAGE_CAPTURE_UPDATED", capture: session() }, "*");

  // BBB stores the authenticated meeting name in session storage during the
  // join flow (see join-handler/presenceManager/service.ts). Read it only as
  // a fallback; the visible BBB title is normally the most useful exported
  // meeting label.
  const storedMeetingName = () => {
    try {
      const value = sessionStorage.getItem("meetingName");
      return typeof value === "string" && value.trim() ? value.trim() : null;
    } catch (_) {
      return null;
    }
  };

  const pageMeetingName = () => {
    const title = String(document.title || "").trim();
    // Do not export the generic application title as a meeting name.
    if (title && !/^BigBlueButton\s*$/i.test(title)) return title;
    return storedMeetingName();
  };

  /**
   * Read the exact public client settings used by BBB's HTML5 client for its
   * bbb-webrtc-sfu bridge. These names mirror the BBB source:
   *
   * - public.kurento.wsUrl, listenOnlyMediaServer, videoMediaServer,
   *   signalCandidates and gatheringTimeout
   * - public.media.audio.fullAudioMediaServer, fullAudioOffering,
   *   listenOnlyOffering, transparentListenOnly, iceGatheringTimeout and
   *   stunTurnServersFetchAddress
   *
   * This is a passive settings read. SBC never opens or controls an SFU
   * connection from the extension.
   */
  function bbbWebrtcSfuSnapshot() {
    const settings = window.meetingClientSettings?.public || {};
    const kurento = settings.kurento || {};
    const media = settings.media || {};
    const configuredUrl = kurento.wsUrl;
    const websocketOrigin = location.protocol === "https:" ? "wss:" : "ws:";
    let url = `${websocketOrigin}//${location.host}/bbb-webrtc-sfu`;

    if (typeof configuredUrl === "string" && configuredUrl && configuredUrl !== "HOST") {
      try {
        url = new URL(configuredUrl, location.origin).toString();
      } catch (_) {
        // Preserve the BBB HTML5 default URL when a deployment setting is not
        // a valid browser URL.
      }
    }

    const configuredTimeout = kurento.gatheringTimeout ?? media.iceGatheringTimeout;
    return {
      url,
      audio_media_server: media.audio?.fullAudioMediaServer ?? null,
      listen_only_media_server: kurento.listenOnlyMediaServer ?? null,
      // These three settings control the exact AudioBroker SDP negotiation
      // path. SBC's Python microphone publisher mirrors it rather than
      // assuming that every BBB deployment is a local SDP offerer.
      full_audio_offering: media.fullAudioOffering ?? true,
      listen_only_offering: media.listenOnlyOffering ?? false,
      transparent_listen_only: media.transparentListenOnly ?? true,
      camera_media_server: kurento.videoMediaServer ?? null,
      // ScreenshareBroker uses these source-defined kurento.screenshare
      // fields for a send-only ``type: screenshare`` SFU session.
      screenshare_media_server: kurento.screenshare?.mediaServer ?? null,
      screenshare_bitrate: kurento.screenshare?.bitrate ?? 1500,
      signal_candidates: kurento.signalCandidates ?? false,
      // BBB's HTML5 initial settings use five seconds when no deployment
      // override is supplied.
      ice_gathering_timeout: configuredTimeout ?? 5000,
      stun_turn_url: media.stunTurnServersFetchAddress || "/bigbluebutton/api/stuns",
    };
  }
  function iceCredentialExpiry(turnServers) {
    for (const server of turnServers || []) {
      const value = String(server?.username || "").split(":", 1)[0];
      const timestamp = Number(value);
      if (Number.isFinite(timestamp) && timestamp > 0) {
        return new Date(timestamp * 1000).toISOString();
      }
    }
    return null;
  }
  function observeIceResponse(url, payload) {
    if (!payload || typeof payload !== "object") return;
    const settings = bbbWebrtcSfuSnapshot();
    const expected = String(settings.stun_turn_url || "").split("?")[0];
    const pathname = new URL(String(url), location.href).pathname;
    if (!/stuns|turn/i.test(pathname) && !pathname.endsWith(expected)) return;
    const stunServers = Array.isArray(payload.stunServers) ? payload.stunServers : [];
    const turnServers = Array.isArray(payload.turnServers) ? payload.turnServers : [];
    if (!turnServers.length && !stunServers.length) return;
    // Copy only the normalised browser response. The extension never asks for
    // credentials, retries the request, or changes BBB media behaviour.
    state.iceServers = {
      endpoint: new URL(String(url), location.href).pathname,
      captured_at: new Date().toISOString(),
      expires_at: iceCredentialExpiry(turnServers),
      stun_servers: clone(stunServers),
      turn_servers: clone(turnServers),
    };
    notify();
  }
  function observeMeetingStaticData(url, payload) {
    let pathname;
    try { pathname = new URL(String(url), location.href).pathname; } catch (_) { return; }
    if (!pathname.endsWith("/meetingStaticData")) return;
    const meeting = Array.isArray(payload?.meeting) ? payload.meeting[0] : null;
    if (!meeting || typeof meeting !== "object") return;
    // BBB serves audioBridge/cameraBridge/screenShareBridge in the
    // authenticated meetingStaticData response, not the live GraphQL
    // meeting subscription. Keep only these provider identifiers rather
    // than retaining the entire settings response.
    state.meeting = {
      ...state.meeting,
      id: typeof meeting.meetingId === "string" ? meeting.meetingId : state.meeting.id,
      name: typeof meeting.name === "string" && meeting.name.trim() ? meeting.name.trim() : state.meeting.name,
      audioBridge: typeof meeting.audioBridge === "string" ? meeting.audioBridge : state.meeting.audioBridge,
      cameraBridge: typeof meeting.cameraBridge === "string" ? meeting.cameraBridge : state.meeting.cameraBridge,
      screenShareBridge: typeof meeting.screenShareBridge === "string" ? meeting.screenShareBridge : state.meeting.screenShareBridge,
    };
    refreshObservedPeerStates();
    notify();
  }

  function observeFetchText(url, text) {
    try {
      const payload = JSON.parse(text);
      observeIceResponse(url, payload);
      observeMeetingStaticData(url, payload);
    } catch (_) {}
  }

  function hasFreshTurnCredentials() {
    const credentials = state.iceServers;
    if (!credentials?.turn_servers?.length) return false;
    const expiresAt = Date.parse(credentials.expires_at || "");
    return !Number.isFinite(expiresAt) || expiresAt > Date.now() + 15_000;
  }

  function liveKitAudioIsActive() {
    const bridge = String(state.meeting.audioBridge || "").toLowerCase();
    if (bridge) return bridge === "livekit";
    // Older captures/deployments may not expose the static bridge metadata.
    // In that case BBB's LiveKit token + voice.joined state, with no observed
    // legacy SFU audio start, identifies the active audio path.
    return Boolean(state.livekit.token && state.currentUser.audioJoined && !state.sfu.startRequested);
  }

  function refreshObservedPeerStates() {
    observedPeerUpdates.forEach((update) => update());
  }

  function mediaStatus() {
    const sfu = state.sfu;
    const reasons = [];
    const livekitAudio = liveKitAudioIsActive();

    if (livekitAudio) {
      const livekitPeerConnected = state.livekit.peerConnectionState === "connected";
      if (!state.livekit.token) reasons.push("Waiting for BBB's LiveKit access token.");
      // Some modified BBB deployments don't publish voice.joined reliably.
      // The selected audio bridge plus a connected LiveKit peer with an audio
      // transceiver is stronger evidence that media is actually established.
      if (state.currentUser.audioJoined === false && !livekitPeerConnected) {
        reasons.push("Join BBB audio as a listener or microphone first.");
      }
      if (!livekitPeerConnected) {
        reasons.push("Waiting for BBB's LiveKit media connection to reach connected state.");
      }
      return {
        observer_version: CAPTURE_OBSERVER_VERSION,
        ready: state.detected && Boolean(state.livekit.token)
          && livekitPeerConnected,
        audio_provider: "livekit",
        audio_mode: state.currentUser.listenOnly === true
          ? "listener"
          : (state.currentUser.listenOnly === false ? "microphone" : null),
        audio_joined: typeof state.currentUser.audioJoined === "boolean" ? state.currentUser.audioJoined : null,
        livekit_peer_connection_state: state.livekit.peerConnectionState,
        livekit_ice_connection_state: state.livekit.iceConnectionState,
        turn_credentials: hasFreshTurnCredentials(),
        reasons,
      };
    }

    if (state.meeting.audioBridge
      && String(state.meeting.audioBridge).toLowerCase() !== "bbb-webrtc-sfu") {
      reasons.push(`BBB audio provider "${state.meeting.audioBridge}" is not supported by this extractor yet.`);
      return {
        observer_version: CAPTURE_OBSERVER_VERSION,
        ready: false,
        audio_provider: state.meeting.audioBridge,
        audio_mode: null,
        sfu_socket_open: sfu.socketOpen,
        sfu_audio_success: sfu.audioSuccess,
        peer_connection_state: sfu.peerConnectionState,
        ice_connection_state: sfu.iceConnectionState,
        turn_credentials: hasFreshTurnCredentials(),
        reasons,
      };
    }

    if (!sfu.observed || !sfu.startRequested) {
      reasons.push("Connect to BBB audio as a listener or microphone first.");
    }
    if (!state.iceServers?.turn_servers?.length) {
      reasons.push("Waiting for BBB to retrieve the meeting TURN/ICE credentials.");
    } else if (!hasFreshTurnCredentials()) {
      reasons.push("The captured TURN/ICE credentials have expired; reconnect audio and export a fresh session.");
    }
    if (sfu.startRequested && !sfu.audioSuccess) {
      reasons.push("Waiting for BBB's SFU audio success signal.");
    }
    if (sfu.audioSuccess && sfu.peerConnectionState !== "connected") {
      reasons.push("Waiting for the browser's WebRTC audio peer to connect.");
    }
    return {
      observer_version: CAPTURE_OBSERVER_VERSION,
      ready: state.detected && sfu.socketOpen && sfu.audioSuccess
        && sfu.peerConnectionState === "connected" && hasFreshTurnCredentials(),
      audio_provider: "bbb-webrtc-sfu",
      audio_mode: sfu.audioMode,
      sfu_socket_open: sfu.socketOpen,
      sfu_audio_success: sfu.audioSuccess,
      peer_connection_state: sfu.peerConnectionState,
      ice_connection_state: sfu.iceConnectionState,
      turn_credentials: hasFreshTurnCredentials(),
      reasons,
    };
  }

  const session = () => {
    const media = mediaStatus();
    const bbbVersion = window.meetingClientSettings?.public?.app?.bbbServerVersion;
    const normalizedBbbVersion = typeof bbbVersion === "string" && /^\d+\.\d+(?:\.\d+)?$/.test(bbbVersion)
      ? bbbVersion
      : null;
    return {
      detected: state.detected,
      media,
      session: {
      version: 1,
      metadata: {
        exported_by: "SBC Session Extractor",
        exported_at: new Date().toISOString(),
        page_url: location.href,
        ...(normalizedBbbVersion ? { bbb_version: normalizedBbbVersion } : {}),
      },
      server: location.origin,
      websocket_url: state.websocketUrl,
      meeting_id: state.meeting.id || null,
      meeting_name: state.meeting.name || pageMeetingName() || null,
      audio_bridge: state.meeting.audioBridge || null,
      user_id: state.currentUser.id || null,
      user_name: state.currentUser.name || null,
      role: state.currentUser.role || null,
      protocol: state.protocol,
      connection_payload: clone(state.connectionPayload),
      snapshot: {
        current_user: state.currentUser.id ? {
          user_id: state.currentUser.id,
          auth_token: state.currentUser.authToken || null,
          joined: Boolean(state.currentUser.joined),
          currently_in_meeting: Boolean(state.currentUser.currentlyInMeeting),
          audio_joined: Boolean(state.currentUser.audioJoined),
          listen_only: Boolean(state.currentUser.listenOnly),
          logged_out: Boolean(state.currentUser.loggedOut),
          ejected: Boolean(state.currentUser.ejected),
          join_error_code: state.currentUser.joinErrorCode || null,
          join_error_message: state.currentUser.joinErrorMessage || null,
        } : {},
        media_bridges: {
          audio: state.meeting.audioBridge || null,
          camera: state.meeting.cameraBridge || null,
          screenshare: state.meeting.screenShareBridge || null,
        },
        bbb_webrtc_sfu: bbbWebrtcSfuSnapshot(),
        ...(state.iceServers ? { ice_servers: clone(state.iceServers) } : {}),
        ...(state.meeting.screenShareBridge ? { screenshare_backend: state.meeting.screenShareBridge } : {}),
        ...(state.livekit.token ? { livekit: clone(state.livekit) } : {}),
        // Kept as provenance for Python-side diagnostics. The popup refuses
        // export until this capture is ready, so this is never a GraphQL-only
        // session package.
        media_capture: clone(media),
      },
      headers: {},
    },
    };
  };

  function visit(value, seen = new WeakSet()) {
    if (!value || typeof value !== "object" || seen.has(value)) return;
    seen.add(value);
    if (typeof value.meetingId === "string") {
      // `user` rows contain both `meetingId` and `name`; the latter is the
      // participant/bot name, *not* the meeting title. Only accept BBB's
      // explicitly named `meetingName` property here.
      state.meeting = {
        id: value.meetingId,
        name: typeof value.meetingName === "string" && value.meetingName.trim()
          ? value.meetingName.trim()
          : state.meeting.name,
        screenShareBridge: typeof value.screenShareBridge === "string"
          ? value.screenShareBridge
          : state.meeting.screenShareBridge,
        audioBridge: typeof value.audioBridge === "string"
          ? value.audioBridge
          : state.meeting.audioBridge,
        cameraBridge: typeof value.cameraBridge === "string"
          ? value.cameraBridge
          : state.meeting.cameraBridge,
      };
      refreshObservedPeerStates();
    }
    Object.values(value).forEach((child) => visit(child, seen));
  }

  function observeCurrentUser(payload) {
    const raw = payload?.payload?.data?.user_current;
    const user = Array.isArray(raw) ? raw[0] : raw;
    if (!user || typeof user !== "object") return;
    state.currentUser = {
      ...state.currentUser,
      ...(typeof user.userId === "string" ? { id: user.userId } : {}),
      ...(typeof user.name === "string" ? { name: user.name } : {}),
      ...(typeof user.role === "string" ? { role: user.role } : {}),
      ...(typeof user.authToken === "string" ? { authToken: user.authToken } : {}),
      ...(typeof user.joined === "boolean" ? { joined: user.joined } : {}),
      ...(typeof user.currentlyInMeeting === "boolean" ? { currentlyInMeeting: user.currentlyInMeeting } : {}),
      ...(typeof user.loggedOut === "boolean" ? { loggedOut: user.loggedOut } : {}),
      ...(typeof user.ejected === "boolean" ? { ejected: user.ejected } : {}),
      ...(typeof user.joinErrorCode === "string" ? { joinErrorCode: user.joinErrorCode } : {}),
      ...(typeof user.joinErrorMessage === "string" ? { joinErrorMessage: user.joinErrorMessage } : {}),
    };
    // BBB 4.x replaced user.livekit.livekitToken with a set of room
    // memberships. Only the authenticated user's primary room token is the
    // meeting's primary LiveKit media session; don't export secondary rooms.
    const primaryMembership = Array.isArray(user.livekitRooms)
      ? user.livekitRooms.find((membership) => membership?.purpose === "primary"
        && typeof membership.token === "string" && membership.token.length > 0)
      : null;
    const legacyToken = user.livekit?.livekitToken || user.livekitToken;
    const livekitToken = primaryMembership?.token || legacyToken;
    if (typeof livekitToken === "string" && livekitToken.length > 0) {
      const configuredUrl = window.meetingClientSettings?.public?.media?.livekit?.url;
      state.livekit = {
        ...state.livekit,
        token: livekitToken,
        url: configuredUrl || state.livekit.url || `wss://${location.host}/livekit`,
        // BBB's LiveKit client uses the same browser-authorized TURN
        // credentials captured below. Preserve the deployment relay policy
        // so native clients can use an equivalent ICE configuration.
        force_relay: window.meetingClientSettings?.public?.media?.livekit?.forceRelay === true,
        force_relay_on_firefox: window.meetingClientSettings?.public?.media?.livekit?.forceRelayOnFirefox === true,
        ...(primaryMembership ? {
          room_name: primaryMembership.roomName || null,
          purpose: primaryMembership.purpose,
        } : {}),
      };
      refreshObservedPeerStates();
    }
    if (user.voice && typeof user.voice === "object") {
      state.currentUser = {
        ...state.currentUser,
        audioJoined: typeof user.voice.joined === "boolean" ? user.voice.joined : state.currentUser.audioJoined,
        listenOnly: typeof user.voice.listenOnly === "boolean" ? user.voice.listenOnly : state.currentUser.listenOnly,
      };
      refreshObservedPeerStates();
    }
    refreshObservedPeerStates();
  }

  function observeGraphqlPayload(payload) {
    if (payload?.type === "connection_init" && payload.payload && typeof payload.payload === "object") {
      state.connectionPayload = clone(payload.payload);
    }
    const query = payload?.payload?.query;
    const hits = String(query || "").match(bbbWords) || [];
    if (hits.length >= 2 && /\b(subscription|mutation|query)\b/i.test(String(query))) state.detected = true;
  }

  function isSfuUrl(url) {
    try { return /\/bbb-webrtc-sfu\/?$/i.test(new URL(String(url), location.href).pathname); } catch (_) { return false; }
  }

  function observeSfuOutgoing(payload) {
    if (payload?.id !== "start" || payload?.type !== "audio") return;
    state.sfu = {
      ...state.sfu,
      observed: true,
      startRequested: true,
      startAccepted: false,
      audioSuccess: false,
      audioMode: payload.role === "recv" ? "listener" : "microphone",
      peerConnectionState: "new",
      iceConnectionState: "new",
      lastError: null,
    };
  }

  function observeSfuIncoming(payload) {
    if (!payload || typeof payload !== "object") return;
    if (payload.id === "startResponse" && payload.response === "accepted") {
      state.sfu.startAccepted = true;
    } else if (payload.id === "webRTCAudioSuccess") {
      state.sfu.audioSuccess = true;
    } else if (payload.id === "webRTCAudioError" || payload.id === "error") {
      state.sfu.lastError = payload.reason || "BBB SFU rejected the audio connection";
    }
  }

  function observePeerConnection(peer) {
    const hasAudioTransceiver = () => {
      try {
        return (peer.getTransceivers?.() || []).some((transceiver) =>
          transceiver.receiver?.track?.kind === "audio"
          || transceiver.sender?.track?.kind === "audio");
      } catch (_) {
        return false;
      }
    };
    const update = () => {
      const connectionState = peer.connectionState || "new";
      const iceConnectionState = peer.iceConnectionState || "new";
      // The audio bridge determines the transport we can use as proof. Do
      // not mistake a LiveKit peer for BBB's AudioBroker SFU peer (or vice
      // versa), and do not accept arbitrary page WebRTC peers.
      if (state.sfu.startRequested) {
        state.sfu.peerConnectionState = connectionState;
        state.sfu.iceConnectionState = iceConnectionState;
        if (connectionState === "failed" || connectionState === "closed") {
          state.sfu.lastError = `Browser WebRTC state: ${connectionState}`;
        }
      }
      if (liveKitAudioIsActive() && hasAudioTransceiver()) {
        state.livekit.peerConnectionState = connectionState;
        state.livekit.iceConnectionState = iceConnectionState;
      }
      notify();
    };
    peer.addEventListener("connectionstatechange", update);
    peer.addEventListener("iceconnectionstatechange", update);
    peer.addEventListener("track", update);
    peer.addEventListener("negotiationneeded", update);
    observedPeerUpdates.add(update);
  }

  const NativeWebSocket = window.WebSocket;
  function ObservedWebSocket(...args) {
    const socket = new NativeWebSocket(...args);
    const [url, protocols] = args;
    if (typeof url === "string" && (/graphql/i.test(url) || String(protocols).includes("graphql-transport-ws"))) {
      state.websocketUrl = url;
      state.protocol = Array.isArray(protocols) ? (protocols.includes("graphql-transport-ws") ? "graphql-transport-ws" : protocols[0]) : (protocols || "graphql-transport-ws");
    }
    const sfuSocket = isSfuUrl(url);
    if (sfuSocket) {
      state.sfu.observed = true;
      socket.addEventListener("open", () => { state.sfu.socketOpen = true; notify(); });
      socket.addEventListener("close", () => {
        state.sfu.socketOpen = false;
        state.sfu.audioSuccess = false;
        notify();
      });
      socket.addEventListener("error", () => { state.sfu.lastError = "BBB SFU WebSocket error"; notify(); });
    }
    const nativeSend = socket.send;
    socket.send = function (message) {
      try {
        const payload = typeof message === "string" ? JSON.parse(message) : null;
        observeGraphqlPayload(payload);
        if (sfuSocket) observeSfuOutgoing(payload);
        notify();
      } catch (_) {}
      return nativeSend.call(this, message);
    };
    socket.addEventListener("message", async (event) => {
      try {
        const text = typeof event.data === "string" ? event.data : await event.data.text();
        const payload = JSON.parse(text);
        observeCurrentUser(payload);
        visit(payload);
        if (sfuSocket) observeSfuIncoming(payload);
        notify();
      } catch (_) {}
    });
    return socket;
  }
  ObservedWebSocket.prototype = NativeWebSocket.prototype;
  Object.setPrototypeOf(ObservedWebSocket, NativeWebSocket);
  window.WebSocket = ObservedWebSocket;

  // This observes state changes only. It does not create, alter, or control
  // BBB's WebRTC peer; BBB remains solely responsible for its media flow.
  const NativeRTCPeerConnection = window.RTCPeerConnection;
  if (NativeRTCPeerConnection) {
    function ObservedRTCPeerConnection(...args) {
      const peer = new NativeRTCPeerConnection(...args);
      observePeerConnection(peer);
      return peer;
    }
    ObservedRTCPeerConnection.prototype = NativeRTCPeerConnection.prototype;
    Object.setPrototypeOf(ObservedRTCPeerConnection, NativeRTCPeerConnection);
    window.RTCPeerConnection = ObservedRTCPeerConnection;
  }
  // BBB source fetches STUN/TURN data with ``fetch(..., {credentials:
  // 'include'})``. Observe that already-authorized browser response so a
  // fresh exported session has the exact short-lived ICE configuration.
  const nativeFetch = window.fetch?.bind(window);
  if (nativeFetch) {
    window.fetch = async function observedFetch(...args) {
      const response = await nativeFetch(...args);
      const input = args[0];
      // BBB passes a URL instance to fetch() when requesting
      // /meetingStaticData. Reading only string/Request.url inputs silently
      // missed that response and left the selected audioBridge unknown.
      const url = typeof input === "string"
        ? input
        : (typeof input?.url === "string" ? input.url
          : (typeof input?.href === "string" ? input.href : null));
      if (url) response.clone().text().then((text) => observeFetchText(url, text)).catch(() => {});
      return response;
    };
  }
  const NativeXHR = window.XMLHttpRequest;
  if (NativeXHR) {
    const nativeOpen = NativeXHR.prototype.open;
    NativeXHR.prototype.open = function observedOpen(method, url, ...rest) {
      this.__sbcCaptureUrl = url;
      this.addEventListener("load", () => observeFetchText(this.__sbcCaptureUrl, this.responseText));
      return nativeOpen.call(this, method, url, ...rest);
    };
  }

  window.addEventListener("message", (event) => {
    if (event.source === window && event.data?.type === "SBC_REQUEST_PAGE_CAPTURE") {
      window.postMessage({ type: "SBC_PAGE_CAPTURE", requestId: event.data.requestId, capture: session() }, "*");
    }
  });
})();
