import unittest
from pathlib import Path

import sbc
from sbc.core.client import SBCClient
from sbc.schema import BBB_TABLE_NAMES, TABLE_EVENTS
from sbc.core.session import SBCSession


class SchemaTests(unittest.TestCase):
    def test_every_embedded_bbb_table_has_an_enum_and_event_name(self):
        self.assertEqual(len(BBB_TABLE_NAMES), len(sbc.BBBTable))
        self.assertEqual(len(BBB_TABLE_NAMES), len(TABLE_EVENTS))
        query = sbc.schema.subscription(sbc.BBBTable.NOTIFICATION, "messageId notificationType")
        self.assertIn("notification{messageId notificationType}", query)

    def test_watch_table_turns_a_source_table_into_an_event(self):
        client = SBCClient(
            SBCSession(server="https://bbb.example", websocket_url="wss://bbb.example/graphql"),
            connect=False,
        )
        received = []
        event = client.watch_table(sbc.BBBTable.NOTIFICATION, "messageId", event="notice")
        client.on(event, received.append)
        _, _, handler = client._custom_streams[0]
        handler({"notification": [{"messageId": "n1"}]})
        self.assertEqual(received, [[{"messageId": "n1"}]])

    def test_versioned_catalogs_parse_old_or_future_bbb_schema_source(self):
        source = Path(__file__).resolve().parent.parent / "bigbluebutton-3.0.32" / "bbb-graphql-server" / "bbb-graphql-schema.md"
        catalog = sbc.SchemaCatalog.from_markdown(source, version="2.7")
        self.assertEqual(catalog.version, "2.7")
        self.assertIn("notification", catalog.table_names)
        self.assertIn("messageId", catalog.fields("notification"))
        self.assertIn("notification{createdAt icon", catalog.subscription("notification"))

    def test_bbb_407_schema_is_bundled_with_scalar_and_relationship_coverage(self):
        catalog = sbc.catalogs.get("4.0.7")
        self.assertIs(sbc.catalogs.get("4.0"), catalog)
        self.assertEqual(catalog.version, "4.0.7")
        self.assertEqual(len(catalog.table_names), 64)
        self.assertEqual(len(catalog.type_names), 85)
        self.assertIn("livekitRooms", catalog.relationships("user_current"))
        self.assertEqual(catalog.relationship_type("user_current", "livekitRooms"), "user_livekit_room")
        self.assertEqual(
            catalog.relationship_type("user_current", "breakoutRoomsSummary"),
            "breakoutRoom_user_summary",
        )
        self.assertIn("totalOfBreakoutRooms", catalog.fields("breakoutRoom_user_summary"))
        self.assertIn("meeting", catalog.relationships("user"))
        self.assertIn("meeting{meetingId name}", catalog.subscription("meeting", "meetingId name"))

    def test_bbb_407_client_watch_table_uses_the_bundled_catalog(self):
        client = SBCClient(
            SBCSession(server="https://bbb.example", websocket_url="wss://bbb.example/graphql"),
            connect=False, bbb_version="4.0.7",
        )
        event = client.watch_table("user_livekit_room", "roomName roomSid")
        self.assertEqual(event, "table_user_livekit_room_changed")
        self.assertIn("user_livekit_room{roomName roomSid}", client._custom_streams[0][0])

        client.watch_table("user_livekit_room")
        self.assertIn("user_livekit_room{roomName purpose token}", client._custom_streams[1][0])
