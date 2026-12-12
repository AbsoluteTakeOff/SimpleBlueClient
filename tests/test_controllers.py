import unittest
from types import SimpleNamespace
from unittest.mock import Mock

import sbc
from sbc.core.client import SBCClient
from sbc.models import LockSettings, MediaGroupParticipant, MediaGroupState
from sbc.core.session import SBCSession


class Transport:
    def __init__(self):
        self.last_query = ""
        self.last_variables = {}

    def execute(self, query, variables):
        self.last_query = query
        self.last_variables = variables
        return {"data": {}}


class ControllerTests(unittest.TestCase):
    def setUp(self):
        self.client = SBCClient(
            SBCSession(server="https://bbb.example", websocket_url="wss://bbb.example/graphql"),
            connect=False,
        )
        self.transport = Transport()
        self.client.graphql.transport = self.transport

    def test_typed_poll_and_lock_controller_values(self):
        poll_id = self.client.polls.create(
            "Ready?", ["Yes", "No"], poll_type=sbc.PollType.YES_NO, poll_id="poll-1"
        )
        self.assertEqual(poll_id, "poll-1")
        self.assertIn("pollCreate", self.transport.last_query)
        self.assertEqual(self.transport.last_variables["pollType"], "YN")

        self.client.locks.set(LockSettings(disable_camera=True, lock_on_join=True))
        self.assertIn("meetingLockSettingsSetProps", self.transport.last_query)
        self.assertTrue(self.transport.last_variables["disableCam"])
        self.assertTrue(self.transport.last_variables["lockOnJoin"])

    def test_bbb_407_controller_arguments_follow_current_html5_operations(self):
        client = SBCClient(
            SBCSession(server="https://bbb.example", websocket_url="wss://bbb.example/graphql"),
            connect=False, bbb_version="4.0.7",
        )
        transport = Transport(); client.graphql.transport = transport

        client.breakouts.create([sbc.BreakoutRoom("Room", 1)], duration_minutes=5)
        self.assertEqual(transport.last_variables["durationInSeconds"], 300)
        self.assertIn("inheritLockSettings", transport.last_variables)
        client.breakouts.set_time(2)
        self.assertEqual(transport.last_variables, {"timeInSeconds": 120})

        client.captions.submit_transcript("t1", "hello", "en", caption_type="speech")
        self.assertEqual(transport.last_variables["captionType"], "speech")
        client.captions.speech_options(partial_utterances=True)
        self.assertEqual(transport.last_variables["minUtteranceLength"], 1.0)

        client.locks.set(LockSettings(presenter_policy="moderatorOnly"))
        self.assertEqual(transport.last_variables["presenterPolicy"], "moderatorOnly")
        client.presentations.export("pres-1")
        self.assertEqual(transport.last_variables["fileStateType"], "CONVERTED")

    def test_media_group_models_and_plugin_dashboard_are_ergonomic(self):
        participant = MediaGroupParticipant("u1", sender=True)
        self.client.media_groups.create("group-1", sbc.MediaType.AUDIO, senders=[participant])
        self.assertIn("mediaGroupCreate", self.transport.last_query)
        self.assertEqual(self.transport.last_variables["mediaType"], "audio")
        self.assertEqual(self.transport.last_variables["senders"][0]["userId"], "u1")

        state = MediaGroupState("group-1", "audio", sender=True)
        self.client.media_groups.set_user_state("u1", [state])
        self.assertIn("mediaGroupSetUserState", self.transport.last_query)
        self.assertEqual(self.transport.last_variables["entries"][0]["groupId"], "group-1")

        self.client.plugins.upsert_learning_data("demo", "u1", {"score": 100})
        self.assertIn("pluginLearningAnalyticsDashboardUpsertUserData", self.transport.last_query)

    def test_high_level_read_controllers_return_typed_models(self):
        class ReadTransport(Transport):
            def execute(self, query, variables):
                self.last_query, self.last_variables = query, variables
                if "SBCPolls" in query:
                    return {"data": {"poll": [{"pollId": "p1", "questionText": "Ready?", "options": []}]}}
                if "SBCBreakoutRooms" in query:
                    return {"data": {"breakoutRoom": [{"name": "Room 1", "sequence": 1}]}}
                if "SBCCameras" in query:
                    return {"data": {"user_camera": [{"streamId": "cam", "userId": "u1"}]}}
                if "SBCRecording" in query:
                    return {"data": {"meeting_recording": [{"isRecording": True}]}}
                if "SBCGuests" in query:
                    return {"data": {"user_guest": [{"userId": "u2", "guestStatus": "WAITING", "user": {"name": "Guest"}}]}}
                if "SBCCaptions" in query:
                    return {"data": {"caption": [{"captionId": "c1", "captionText": "hello", "locale": "en"}]}}
                return {"data": {"pres_annotation_curr": [{"pageId": "page", "annotationId": "a1"}]}}

        self.client.graphql.transport = ReadTransport()
        self.assertEqual(self.client.polls.list()[0].question, "Ready?")
        self.assertEqual(self.client.breakout_rooms.list()[0].name, "Room 1")
        self.assertEqual(self.client.cameras.list()[0].stream_id, "cam")
        self.assertTrue(self.client.recordings.status().recording)
        self.assertEqual(self.client.guests.list()[0].name, "Guest")
        self.assertEqual(self.client.captions.transcript()[0].text, "hello")
        self.assertEqual(self.client.whiteboards.current()[0].page_id, "page")

    def test_screenshare_controller_creates_and_delegates_mutable_visuals(self):
        board = self.client.screenshare.textboard("Ready", title="SBC", width=800, height=450)
        self.assertEqual((board.width, board.height, board.text), (800, 450, "Ready"))

        start = Mock()
        stop = Mock()
        play = Mock()
        self.client.media.screenshare = SimpleNamespace(start=start, stop=stop, play=play, active=True)
        self.client.screenshare.start(board)
        start.assert_called_once_with(board)
        self.client.screenshare.play("status.mp4", loop=False, frame_rate=24)
        play.assert_called_once_with("status.mp4", loop=False, frame_rate=24)
        self.assertTrue(self.client.screenshare.active)
        self.client.screenshare.stop()
        stop.assert_called_once_with()

    def test_chat_markdown_and_custom_unicode_reactions_are_forwarded_verbatim(self):
        message = (
            self.client.chat.markdown()
            .heading("جلسهٔ امروز", level=2)
            .paragraph("**Important** — details in `client.chat`.")
            .quote("یک پیام راست‌چین\nبا چند خط")
            .code_block("print('hello')\n```", language="python")
            .build()
        )

        self.client.chat.send_markdown(message, chat_id="chat-1", reply_to="message-0")
        self.assertIn("chatSendMessage", self.transport.last_query)
        self.assertEqual(self.transport.last_variables["chatId"], "chat-1")
        self.assertEqual(self.transport.last_variables["replyToMessageId"], "message-0")
        self.assertEqual(self.transport.last_variables["chatMessageInMarkdownFormat"], message)
        self.assertIn("جلسهٔ امروز", message)
        self.assertIn("````python", message)  # fence safely exceeds the embedded triple ticks

        self.client.chat.edit_markdown("chat-1", "message-0", "~~not assumed to render~~")
        self.assertIn("chatEditMessage", self.transport.last_query)
        self.assertEqual(self.transport.last_variables["chatMessageInMarkdownFormat"], "~~not assumed to render~~")

        custom_emoji = "🛰️"
        self.client.chat.react("chat-1", "message-0", custom_emoji)
        self.assertEqual(self.transport.last_variables["reactionEmoji"], custom_emoji)
        self.client.reactions.set(custom_emoji)
        self.assertEqual(self.transport.last_variables["reactionEmoji"], custom_emoji)
        self.client.reactions.set_status("🪻")
        self.assertEqual(self.transport.last_variables["emoji"], "🪻")

    def test_markdown_builder_validation_and_empty_reactions(self):
        with self.assertRaises(ValueError):
            self.client.chat.markdown().heading("bad", level=7)
        with self.assertRaises(ValueError):
            self.client.chat.markdown().bullet_list([])
        with self.assertRaises(ValueError):
            self.client.chat.send_markdown("  ")
        with self.assertRaises(ValueError):
            self.client.chat.react("chat-1", "message-0", " ")
        with self.assertRaises(ValueError):
            self.client.reactions.set("")
