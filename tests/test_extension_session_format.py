import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from sbc.core.session import SBCSession

class ExtensionSessionFormatTests(unittest.TestCase):
    def test_json_sbc_envelope_matches_extension_canonical_format(self):
        session = {"version": 1, "server": "https://bbb.example", "websocket_url": "wss://bbb.example/graphql", "metadata": {"exported_by": "SBC Chrome Extension"}}
        canonical = json.dumps(session, sort_keys=True, separators=(",", ":"))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "chrome.sbc"
            path.write_text(json.dumps({"session": session, "sha256": hashlib.sha256(canonical.encode()).hexdigest()}), encoding="utf-8")
            self.assertEqual(SBCSession.load(path).server, "https://bbb.example")

    def test_extractor_captures_the_sfu_audio_settings_needed_by_python_media(self):
        source = (Path(__file__).resolve().parents[1] / "extension" / "page-capture.js").read_text(encoding="utf-8")
        for field in (
            "audio_media_server", "listen_only_media_server", "full_audio_offering",
            "listen_only_offering", "transparent_listen_only", "camera_media_server",
            "screenshare_media_server", "screenshare_bitrate", "signal_candidates",
            "ice_gathering_timeout", "stun_turn_url", "ice_servers", "turn_servers",
        ):
            self.assertIn(field, source)

    def test_extractor_refuses_graphql_only_exports_until_bbb_media_is_ready(self):
        page_source = (Path(__file__).resolve().parents[1] / "extension" / "page-capture.js").read_text(encoding="utf-8")
        popup_source = (Path(__file__).resolve().parents[1] / "extension" / "popup.js").read_text(encoding="utf-8")
        worker_source = (Path(__file__).resolve().parents[1] / "extension" / "background.js").read_text(encoding="utf-8")

        for field in (
            "sfu_audio_success", "peer_connection_state", "turn_credentials",
            "webRTCAudioSuccess", "Connect to BBB audio as a listener or microphone first.",
        ):
            self.assertIn(field, page_source)
        self.assertIn("Connect BBB audio before export", popup_source)
        self.assertIn("BBB media is not ready yet.", worker_source)

    def test_extractor_handles_livekit_audio_provider(self):
        root = Path(__file__).resolve().parents[1]
        page_source = (root / "extension" / "page-capture.js").read_text(encoding="utf-8")
        popup_source = (root / "extension" / "popup.js").read_text(encoding="utf-8")

        # BBB 3.x supplies bridge selection through meetingStaticData, while
        # joined/listen-only state is in user_current.voice. LiveKit does not
        # emit BBB AudioBroker's `webRTCAudioSuccess` message.
        for field in (
            "observeMeetingStaticData", "audioBridge", "cameraBridge",
            "screenShareBridge", "payload?.payload?.data?.user_current",
            "audioJoined", "liveKitAudioIsActive", "getTransceivers",
            'audio_provider: "livekit"', "peerConnectionState === \"connected\"",
            'membership?.purpose === "primary"', "input?.href", "force_relay:", "CAPTURE_OBSERVER_VERSION = 4",
        ):
            self.assertIn(field, page_source)
        self.assertIn("Waiting for BBB LiveKit audio", popup_source)
        self.assertIn("legacy BBB audio SFU", popup_source)
        self.assertIn("older capture script", popup_source)

    def test_worker_accepts_connected_livekit_audio_peer_when_voice_flag_is_missing_or_stale(self):
        worker_source = (Path(__file__).resolve().parents[1] / "extension" / "background.js").read_text(encoding="utf-8")
        for field in (
            "function liveKitTransportIsReady", "media.audio_provider === \"livekit\"",
            "media.livekit_peer_connection_state === \"connected\"",
            "capture?.session?.snapshot?.livekit?.token", "observer_version >= 4",
            'readiness_basis: "livekit-audio-peer-connected"',
        ):
            self.assertIn(field, worker_source)

    def test_extractor_uses_authenticated_current_user_not_last_chat_author(self):
        source = (Path(__file__).resolve().parents[1] / "extension" / "page-capture.js").read_text(encoding="utf-8")
        popup_source = (Path(__file__).resolve().parents[1] / "extension" / "popup.js").read_text(encoding="utf-8")
        worker_source = (Path(__file__).resolve().parents[1] / "extension" / "background.js").read_text(encoding="utf-8")
        manifest = json.loads((Path(__file__).resolve().parents[1] / "extension" / "manifest.json").read_text(encoding="utf-8"))
        self.assertIn("const raw = payload?.payload?.data?.user_current", source)
        self.assertIn("...(typeof user.name === \"string\" ? { name: user.name } : {})", source)
        self.assertNotIn("id: value.userId, name: value.name", source)
        self.assertIn("observer_version: CAPTURE_OBSERVER_VERSION", source)
        self.assertIn("media?.observer_version !== 4", popup_source)
        self.assertIn("capture?.media?.observer_version >= 4", worker_source)
        self.assertEqual(manifest["version"], "1.0.12")

    def test_session_loader_preserves_extracted_sfu_negotiation_settings(self):
        session = {
            "version": 1, "server": "https://bbb.example", "websocket_url": "wss://bbb.example/graphql",
            "snapshot": {"bbb_webrtc_sfu": {
                "transparent_listen_only": True, "full_audio_offering": True,
                "audio_media_server": "mediasoup",
            }},
        }
        canonical = json.dumps(session, sort_keys=True, separators=(",", ":"))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "chrome.sbc"
            path.write_text(json.dumps({"session": session, "sha256": hashlib.sha256(canonical.encode()).hexdigest()}), encoding="utf-8")
            loaded = SBCSession.load(path)
        self.assertEqual(loaded.snapshot["bbb_webrtc_sfu"]["audio_media_server"], "mediasoup")
        self.assertTrue(loaded.snapshot["bbb_webrtc_sfu"]["transparent_listen_only"])
