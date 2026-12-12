# SBC API Reference

The release build generates action references and typing signatures for the
bundled BBB 3.0.32 and 4.0.7 mutation registries. Select the matching deployment
when opening a session with `bbb_version="3.0.32"` or `bbb_version="4.0.7"`;
the Chrome extractor records the version when it is exposed by BBB settings.
Versioned source-schema catalogs are bundled for both releases.

## Main controllers

| Controller | Read API | Mutation API |
| --- | --- | --- |
| `client.polls` | `list()` | `create`, `publish`, `vote`, `answer`, `cancel` |
| `client.breakout_rooms` | `list()` | `create`, `move`, `end_all`, `set_time` |
| `client.cameras` | `list()` | `start`, `stop`, `pin`, `eject` |
| `client.recordings` | `status()` | `start`, `stop` |
| `client.guests` | `list()` | `policy`, `approve`, `deny`, `lobby_message` |
| `client.captions` | `transcript()` | `submit`, `submit_transcript`, `speech_locale` |
| `client.whiteboards` | `current()` | `submit`, `delete`, `clear`, `cursor` |
| `client.screenshare` | `current()`, `surface()`, `textboard()` | `start`, `play`, `image`, `stop`, `set_as_content` |

## Events

```python
@client.on(sbc.Event.USER_JOINED, priority=10, when=lambda user: not user.bot)
def welcome(user: sbc.User) -> None:
    client.chat.send(f"Welcome {user.name}")

@client.once(sbc.Event.USER_TALKING)
def first_speaker(user: sbc.User) -> None:
    print(user.name)
```

Use `client.watch_table("notification", "messageId notificationType")` or any
other table from `client.schema_catalog` and handle its
`table_notification_changed` event. ``client.actions`` provides every
mutation in the selected version's registry.
