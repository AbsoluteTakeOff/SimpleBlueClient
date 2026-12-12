# Generated SBC Action Reference

Generated from the bundled BBB 3.0.32 action schema.

## `all_users_clear_emoji()`

BBB mutation: `allUsersClearEmoji`.

## `all_users_clear_reaction()`

BBB mutation: `allUsersClearReaction`.

## `media_group_create(id: str, media_type: str, locked: bool | None = None, record: bool | None = None, senders: list[Any] | None = None, receivers: list[Any] | None = None)`

BBB mutation: `mediaGroupCreate`.

## `media_group_destroy(id: str, media_type: str)`

BBB mutation: `mediaGroupDestroy`.

## `media_group_set_user_state(user_id: str, entries: list[Any], scope: str)`

BBB mutation: `mediaGroupSetUserState`.

## `breakout_room_create(record: bool, capture_notes: bool | None = None, capture_slides: bool | None = None, duration_in_minutes: int, send_invite_to_moderators: bool, rooms: list[Any])`

BBB mutation: `breakoutRoomCreate`.

## `breakout_room_end_all()`

BBB mutation: `breakoutRoomEndAll`.

## `breakout_room_move_user(user_id: str, from_breakout_room_meeting_id: str, to_breakout_room_meeting_id: str)`

BBB mutation: `breakoutRoomMoveUser`.

## `breakout_room_request_join_url(breakout_room_meeting_id: str)`

BBB mutation: `breakoutRoomRequestJoinUrl`.

## `breakout_room_send_message_to_all(message: str)`

BBB mutation: `breakoutRoomSendMessageToAll`.

## `breakout_room_set_invite_dismissed()`

BBB mutation: `breakoutRoomSetInviteDismissed`.

## `breakout_room_set_time(time_in_minutes: int)`

BBB mutation: `breakoutRoomSetTime`.

## `camera_broadcast_start(stream: str)`

BBB mutation: `cameraBroadcastStart`.

## `camera_broadcast_stop(stream: str)`

BBB mutation: `cameraBroadcastStop`.

## `camera_set_show_as_content(stream_id: str, show_as_content: bool)`

BBB mutation: `cameraSetShowAsContent`.

## `caption_add_locale(locale: str)`

BBB mutation: `captionAddLocale`.

## `caption_submit_text(transcript_id: str, start: int, end: int, text: str, transcript: str, locale: str, is_final: bool)`

BBB mutation: `captionSubmitText`.

## `caption_submit_transcript(transcript_id: str, transcript: str, locale: str)`

BBB mutation: `captionSubmitTranscript`.

## `chat_create_with_user(user_id: str)`

BBB mutation: `chatCreateWithUser`.

## `chat_delete_message(chat_id: str, message_id: str)`

BBB mutation: `chatDeleteMessage`.

## `chat_delete_message_reaction(chat_id: str, message_id: str, reaction_emoji: str)`

BBB mutation: `chatDeleteMessageReaction`.

## `chat_edit_message(chat_id: str, message_id: str, chat_message_in_markdown_format: str)`

BBB mutation: `chatEditMessage`.

## `chat_public_clear_history()`

BBB mutation: `chatPublicClearHistory`.

## `chat_remove(chat_id: str)`

BBB mutation: `chatRemove`.

## `chat_send_message(chat_id: str, chat_message_in_markdown_format: str, reply_to_message_id: str | None = None, metadata: Any | None = None)`

BBB mutation: `chatSendMessage`.

## `chat_send_message_reaction(chat_id: str, message_id: str, reaction_emoji: str)`

BBB mutation: `chatSendMessageReaction`.

## `chat_set_last_seen()`

BBB mutation: `chatSetLastSeen`.

## `chat_set_typing(chat_id: str | None = None)`

BBB mutation: `chatSetTyping`.

## `chat_set_visible(visible: bool)`

BBB mutation: `chatSetVisible`.

## `echo_test_running_at()`

BBB mutation: `echoTestRunningAt`.

## `external_video_start(external_video_url: str)`

BBB mutation: `externalVideoStart`.

## `external_video_stop()`

BBB mutation: `externalVideoStop`.

## `external_video_update(status: str, rate: float, time: float, state: float)`

BBB mutation: `externalVideoUpdate`.

## `guest_users_set_lobby_message(message: str)`

BBB mutation: `guestUsersSetLobbyMessage`.

## `guest_users_set_lobby_message_private(guest_id: str, message: str)`

BBB mutation: `guestUsersSetLobbyMessagePrivate`.

## `guest_users_set_policy(guest_policy: str)`

BBB mutation: `guestUsersSetPolicy`.

## `guest_users_submit_approval_status(guests: list[Any])`

BBB mutation: `guestUsersSubmitApprovalStatus`.

## `meeting_end()`

BBB mutation: `meetingEnd`.

## `meeting_layout_set_props(layout: str, sync_with_presenter_layout: bool, presentation_is_open: bool, is_resizing: bool, camera_position: str | None = None, focused_camera: str, presentation_video_rate: float)`

BBB mutation: `meetingLayoutSetProps`.

## `meeting_layout_set_screenshare_as_content(screenshare_as_content: bool)`

BBB mutation: `meetingLayoutSetScreenshareAsContent`.

## `meeting_layout_set_sync_with_presenter_layout(sync_with_presenter_layout: bool)`

BBB mutation: `meetingLayoutSetSyncWithPresenterLayout`.

## `meeting_lock_settings_set_props(disable_cam: bool, disable_mic: bool, disable_priv_chat: bool, disable_pub_chat: bool, disable_notes: bool, hide_user_list: bool, lock_on_join: bool, lock_on_join_configurable: bool, hide_viewers_cursor: bool, hide_viewers_annotation: bool)`

BBB mutation: `meetingLockSettingsSetProps`.

## `meeting_recording_set_status(recording: bool)`

BBB mutation: `meetingRecordingSetStatus`.

## `meeting_set_muted(muted: bool, except_presenter: bool | None = None)`

BBB mutation: `meetingSetMuted`.

## `meeting_set_webcam_only_for_moderator(webcams_only_for_moderator: bool)`

BBB mutation: `meetingSetWebcamOnlyForModerator`.

## `plugin_data_channel_delete_entry(plugin_name: str, channel_name: str, sub_channel_name: str, entry_id: str)`

BBB mutation: `pluginDataChannelDeleteEntry`.

## `plugin_data_channel_push_entry(plugin_name: str, sub_channel_name: str, channel_name: str, payload_json: str, to_roles: list[str], to_user_ids: list[str])`

BBB mutation: `pluginDataChannelPushEntry`.

## `plugin_data_channel_replace_entry(plugin_name: str, sub_channel_name: str, channel_name: str, entry_id: str, payload_json: str)`

BBB mutation: `pluginDataChannelReplaceEntry`.

## `plugin_data_channel_reset(plugin_name: str, channel_name: str, sub_channel_name: str)`

BBB mutation: `pluginDataChannelReset`.

## `plugin_learning_analytics_dashboard_upsert_user_data(target_user_id: str, user_data_for_learning_analytics_dashboard: Any, plugin_name: str)`

BBB mutation: `pluginLearningAnalyticsDashboardUpsertUserData`.

## `plugin_learning_analytics_dashboard_delete_user_data(target_user_id: str, user_data_for_learning_analytics_dashboard: Any, plugin_name: str)`

BBB mutation: `pluginLearningAnalyticsDashboardDeleteUserData`.

## `plugin_learning_analytics_dashboard_clear_all_users_data(card_title: str, plugin_name: str)`

BBB mutation: `pluginLearningAnalyticsDashboardClearAllUsersData`.

## `plugin_persist_event(payload_json: Any, event_name: str, plugin_name: str)`

BBB mutation: `pluginPersistEvent`.

## `poll_cancel()`

BBB mutation: `pollCancel`.

## `poll_create(poll_id: str, poll_type: str, secret_poll: bool, question: str, multiple_response: bool, quiz: bool, answers: list[str] | None = None, correct_answer: str | None = None)`

BBB mutation: `pollCreate`.

## `poll_publish_result(poll_id: str, show_answer: bool | None = None)`

BBB mutation: `pollPublishResult`.

## `poll_submit_user_typed_vote(poll_id: str, answer: str)`

BBB mutation: `pollSubmitUserTypedVote`.

## `poll_submit_user_vote(poll_id: str, answer_ids: list[int] | None = None)`

BBB mutation: `pollSubmitUserVote`.

## `pres_annotation_delete(page_id: str, annotations_ids: list[str])`

BBB mutation: `presAnnotationDelete`.

## `pres_annotation_delete_all(page_id: str)`

BBB mutation: `presAnnotationDeleteAll`.

## `pres_annotation_submit(page_id: str, annotations: Any)`

BBB mutation: `presAnnotationSubmit`.

## `presentation_export(presentation_id: str, file_state_type: str | None = None)`

BBB mutation: `presentationExport`.

## `presentation_publish_cursor(whiteboard_id: str, x_percent: float, y_percent: float)`

BBB mutation: `presentationPublishCursor`.

## `presentation_remove(presentation_id: str)`

BBB mutation: `presentationRemove`.

## `presentation_request_upload_token(pod_id: str, filename: str, upload_temporary_id: str)`

BBB mutation: `presentationRequestUploadToken`.

## `presentation_set_current(presentation_id: str)`

BBB mutation: `presentationSetCurrent`.

## `presentation_set_downloadable(presentation_id: str, downloadable: bool, file_state_type: str)`

BBB mutation: `presentationSetDownloadable`.

## `presentation_set_page(presentation_id: str, page_id: str)`

BBB mutation: `presentationSetPage`.

## `presentation_set_page_infinite_whiteboard(infinite_whiteboard: bool, page_id: str)`

BBB mutation: `presentationSetPageInfiniteWhiteboard`.

## `presentation_set_upload_completion_notified(presentation_id: str)`

BBB mutation: `presentationSetUploadCompletionNotified`.

## `user_set_whiteboard_write_access(user_ids: list[str] | None = None, all_users: bool, whiteboard_write_access: bool)`

BBB mutation: `userSetWhiteboardWriteAccess`.

## `presentation_set_zoom(presentation_id: str, page_id: str, page_num: int, x_offset: float, y_offset: float, width_ratio: float, height_ratio: float)`

BBB mutation: `presentationSetZoom`.

## `shared_notes_create_session(shared_notes_ext_id: str)`

BBB mutation: `sharedNotesCreateSession`.

## `shared_notes_set_pinned(shared_notes_ext_id: str, pinned: bool)`

BBB mutation: `sharedNotesSetPinned`.

## `timer_activate(stopwatch: bool, running: bool, time: int, track: str | None = None)`

BBB mutation: `timerActivate`.

## `timer_deactivate()`

BBB mutation: `timerDeactivate`.

## `timer_reset()`

BBB mutation: `timerReset`.

## `timer_set_song_track(track: str)`

BBB mutation: `timerSetSongTrack`.

## `timer_set_time(time: int)`

BBB mutation: `timerSetTime`.

## `timer_start()`

BBB mutation: `timerStart`.

## `timer_stop()`

BBB mutation: `timerStop`.

## `timer_switch_mode(stopwatch: bool)`

BBB mutation: `timerSwitchMode`.

## `user_eject_cameras(user_id: str)`

BBB mutation: `userEjectCameras`.

## `user_eject_from_meeting(user_id: str, ban_user: bool)`

BBB mutation: `userEjectFromMeeting`.

## `user_eject_from_voice(user_id: str, ban_user: bool | None = None)`

BBB mutation: `userEjectFromVoice`.

## `user_join_meeting(auth_token: str, client_type: str)`

BBB mutation: `userJoinMeeting`.

## `user_leave_meeting()`

BBB mutation: `userLeaveMeeting`.

## `user_send_activity_sign()`

BBB mutation: `userSendActivitySign`.

## `user_set_away(away: bool)`

BBB mutation: `userSetAway`.

## `user_set_camera_pinned(user_id: str, pinned: bool)`

BBB mutation: `userSetCameraPinned`.

## `user_set_caption_locale(locale: str, provider: str)`

BBB mutation: `userSetCaptionLocale`.

## `user_set_client_settings(user_client_settings_json: Any)`

BBB mutation: `userSetClientSettings`.

## `user_set_connection_alive(client_session_u_u_i_d: str, network_rtt_in_ms: float, application_rtt_in_ms: float | None = None, trace_log: str | None = None)`

BBB mutation: `userSetConnectionAlive`.

## `user_set_deafened(user_id: str, deafened: bool)`

BBB mutation: `userSetDeafened`.

## `user_set_emoji_status(emoji: str)`

BBB mutation: `userSetEmojiStatus`.

## `user_set_exit_reason(exit_reason: str)`

BBB mutation: `userSetExitReason`.

## `user_set_listen_only_input(listen_only_input_device: bool)`

BBB mutation: `userSetListenOnlyInput`.

## `user_set_locked(user_id: str, locked: bool)`

BBB mutation: `userSetLocked`.

## `user_set_muted(user_id: str | None = None, muted: bool)`

BBB mutation: `userSetMuted`.

## `user_set_presenter(user_id: str)`

BBB mutation: `userSetPresenter`.

## `user_set_raise_hand(raise_hand: bool, user_id: str | None = None)`

BBB mutation: `userSetRaiseHand`.

## `user_set_reaction_emoji(reaction_emoji: str)`

BBB mutation: `userSetReactionEmoji`.

## `user_set_role(user_id: str, role: str)`

BBB mutation: `userSetRole`.

## `user_set_speech_locale(locale: str, provider: str)`

BBB mutation: `userSetSpeechLocale`.

## `user_set_speech_options(partial_utterances: bool, min_utterance_length: float | None = None)`

BBB mutation: `userSetSpeechOptions`.

## `user_set_talking(talking: bool)`

BBB mutation: `userSetTalking`.

## `user_set_user_lock_settings(user_id: str, disable_pub_chat: bool)`

BBB mutation: `userSetUserLockSettings`.

## `user_third_party_info_resquest(external_user_id: str)`

BBB mutation: `userThirdPartyInfoResquest`.

## `user_transfer_voice_to_meeting(from_meeting_id: str, to_meeting_id: str)`

BBB mutation: `userTransferVoiceToMeeting`.

# Generated SBC Action Reference

Generated from the bundled BBB 4.0.7 action schema.

## `all_users_clear_emoji()`

BBB mutation: `allUsersClearEmoji`.

## `all_users_clear_reaction()`

BBB mutation: `allUsersClearReaction`.

## `media_group_create(id: str, media_type: str, locked: bool | None = None, record: bool | None = None, senders: list[Any] | None = None, receivers: list[Any] | None = None)`

BBB mutation: `mediaGroupCreate`.

## `media_group_destroy(id: str, media_type: str)`

BBB mutation: `mediaGroupDestroy`.

## `media_group_set_user_state(user_id: str, entries: list[Any], scope: str)`

BBB mutation: `mediaGroupSetUserState`.

## `breakout_room_create(record: bool, capture_notes: bool, capture_slides: bool, duration_in_seconds: int, send_invite_to_moderators: bool, inherit_lock_settings: bool, rooms: list[Any])`

BBB mutation: `breakoutRoomCreate`.

## `breakout_room_end_all()`

BBB mutation: `breakoutRoomEndAll`.

## `breakout_room_move_user(user_id: str, from_breakout_room_meeting_id: str, to_breakout_room_meeting_id: str)`

BBB mutation: `breakoutRoomMoveUser`.

## `breakout_room_unassign_user(user_id: str, breakout_room_meeting_id: str)`

BBB mutation: `breakoutRoomUnassignUser`.

## `breakout_room_request_join_url(breakout_room_meeting_id: str)`

BBB mutation: `breakoutRoomRequestJoinUrl`.

## `breakout_room_send_message_to_all(message: str)`

BBB mutation: `breakoutRoomSendMessageToAll`.

## `breakout_room_call_moderator(breakout_room_id: str)`

BBB mutation: `breakoutRoomCallModerator`.

## `breakout_room_set_invite_dismissed()`

BBB mutation: `breakoutRoomSetInviteDismissed`.

## `breakout_room_set_time(time_in_seconds: int)`

BBB mutation: `breakoutRoomSetTime`.

## `camera_broadcast_start(stream: str)`

BBB mutation: `cameraBroadcastStart`.

## `camera_broadcast_stop(stream: str)`

BBB mutation: `cameraBroadcastStop`.

## `camera_set_show_as_content(stream_id: str, show_as_content: bool)`

BBB mutation: `cameraSetShowAsContent`.

## `caption_add_locale(locale: str)`

BBB mutation: `captionAddLocale`.

## `caption_submit_text(transcript_id: str, start: int, end: int, text: str, transcript: str, locale: str, is_final: bool)`

BBB mutation: `captionSubmitText`.

## `caption_submit_transcript(transcript_id: str, transcript: str, locale: str, caption_type: str)`

BBB mutation: `captionSubmitTranscript`.

## `chat_create_with_user(user_id: str)`

BBB mutation: `chatCreateWithUser`.

## `chat_set_pinned(chat_id: str, message_id: str, pinned: bool)`

BBB mutation: `chatSetPinned`.

## `chat_delete_message(chat_id: str, message_id: str)`

BBB mutation: `chatDeleteMessage`.

## `chat_delete_message_reaction(chat_id: str, message_id: str, reaction_emoji: str)`

BBB mutation: `chatDeleteMessageReaction`.

## `chat_edit_message(chat_id: str, message_id: str, chat_message_in_markdown_format: str)`

BBB mutation: `chatEditMessage`.

## `chat_public_clear_history()`

BBB mutation: `chatPublicClearHistory`.

## `chat_remove(chat_id: str)`

BBB mutation: `chatRemove`.

## `chat_send_message(chat_id: str, chat_message_in_markdown_format: str, reply_to_message_id: str | None = None, metadata: Any | None = None)`

BBB mutation: `chatSendMessage`.

## `chat_send_message_reaction(chat_id: str, message_id: str, reaction_emoji: str)`

BBB mutation: `chatSendMessageReaction`.

## `chat_set_last_seen(chat_id: str | None = None, last_seen_at: str | None = None)`

BBB mutation: `chatSetLastSeen`.

## `chat_set_typing(chat_id: str | None = None)`

BBB mutation: `chatSetTyping`.

## `chat_set_visible(visible: bool)`

BBB mutation: `chatSetVisible`.

## `echo_test_running_at()`

BBB mutation: `echoTestRunningAt`.

## `external_video_start(external_video_url: str)`

BBB mutation: `externalVideoStart`.

## `external_video_stop()`

BBB mutation: `externalVideoStop`.

## `external_video_update(status: str, rate: float, time: float, state: float)`

BBB mutation: `externalVideoUpdate`.

## `guest_users_set_lobby_message(message: str)`

BBB mutation: `guestUsersSetLobbyMessage`.

## `guest_users_set_lobby_message_private(guest_id: str, message: str)`

BBB mutation: `guestUsersSetLobbyMessagePrivate`.

## `guest_users_set_policy(guest_policy: str)`

BBB mutation: `guestUsersSetPolicy`.

## `guest_users_submit_approval_status(guests: list[Any])`

BBB mutation: `guestUsersSubmitApprovalStatus`.

## `meeting_end()`

BBB mutation: `meetingEnd`.

## `meeting_layout_set_props(layout: str, sync_with_presenter_layout: bool, presentation_is_open: bool, is_resizing: bool, camera_position: str | None = None, focused_camera: str, presentation_video_rate: float)`

BBB mutation: `meetingLayoutSetProps`.

## `meeting_layout_set_screenshare_as_content(screenshare_as_content: bool)`

BBB mutation: `meetingLayoutSetScreenshareAsContent`.

## `meeting_layout_set_sync_with_presenter_layout(sync_with_presenter_layout: bool)`

BBB mutation: `meetingLayoutSetSyncWithPresenterLayout`.

## `meeting_lock_settings_set_props(disable_cam: bool, disable_mic: bool, disable_priv_chat: bool, disable_pub_chat: bool, disable_notes: bool, hide_user_list: bool, lock_on_join: bool, lock_on_join_configurable: bool, hide_viewers_cursor: bool, hide_viewers_annotation: bool, presenter_policy: str)`

BBB mutation: `meetingLockSettingsSetProps`.

## `meeting_recording_set_status(recording: bool)`

BBB mutation: `meetingRecordingSetStatus`.

## `meeting_set_muted(muted: bool, except_presenter: bool | None = None)`

BBB mutation: `meetingSetMuted`.

## `meeting_set_webcam_only_for_moderator(webcams_only_for_moderator: bool)`

BBB mutation: `meetingSetWebcamOnlyForModerator`.

## `plugin_data_channel_delete_entry(plugin_name: str, channel_name: str, sub_channel_name: str, entry_id: str)`

BBB mutation: `pluginDataChannelDeleteEntry`.

## `plugin_data_channel_push_entry(plugin_name: str, sub_channel_name: str, channel_name: str, payload_json: str, to_roles: list[str], to_user_ids: list[str])`

BBB mutation: `pluginDataChannelPushEntry`.

## `plugin_data_channel_replace_entry(plugin_name: str, sub_channel_name: str, channel_name: str, entry_id: str, payload_json: str)`

BBB mutation: `pluginDataChannelReplaceEntry`.

## `plugin_data_channel_reset(plugin_name: str, channel_name: str, sub_channel_name: str)`

BBB mutation: `pluginDataChannelReset`.

## `plugin_learning_analytics_dashboard_upsert_user_data(target_user_id: str, user_data_for_learning_analytics_dashboard: Any, plugin_name: str)`

BBB mutation: `pluginLearningAnalyticsDashboardUpsertUserData`.

## `plugin_learning_analytics_dashboard_delete_user_data(target_user_id: str, user_data_for_learning_analytics_dashboard: Any, plugin_name: str)`

BBB mutation: `pluginLearningAnalyticsDashboardDeleteUserData`.

## `plugin_learning_analytics_dashboard_clear_all_users_data(card_title: str, plugin_name: str)`

BBB mutation: `pluginLearningAnalyticsDashboardClearAllUsersData`.

## `plugin_persist_event(payload_json: Any, event_name: str, plugin_name: str)`

BBB mutation: `pluginPersistEvent`.

## `poll_cancel()`

BBB mutation: `pollCancel`.

## `poll_create(poll_id: str, poll_type: str, secret_poll: bool, question: str, multiple_response: bool, quiz: bool, answers: list[str] | None = None, correct_answer: str | None = None)`

BBB mutation: `pollCreate`.

## `poll_publish_result(poll_id: str, show_answer: bool | None = None)`

BBB mutation: `pollPublishResult`.

## `poll_submit_user_typed_vote(poll_id: str, answer: str)`

BBB mutation: `pollSubmitUserTypedVote`.

## `poll_submit_user_vote(poll_id: str, answer_ids: list[int] | None = None)`

BBB mutation: `pollSubmitUserVote`.

## `pres_annotation_delete(page_id: str, annotations_ids: list[str])`

BBB mutation: `presAnnotationDelete`.

## `pres_annotation_delete_all(page_id: str)`

BBB mutation: `presAnnotationDeleteAll`.

## `pres_annotation_submit(page_id: str, annotations: Any)`

BBB mutation: `presAnnotationSubmit`.

## `presentation_export(presentation_id: str, file_state_type: str)`

BBB mutation: `presentationExport`.

## `presentation_publish_cursor(whiteboard_id: str, x_percent: float, y_percent: float)`

BBB mutation: `presentationPublishCursor`.

## `presentation_remove(presentation_id: str)`

BBB mutation: `presentationRemove`.

## `presentation_request_upload_token(pod_id: str, filename: str, upload_temporary_id: str)`

BBB mutation: `presentationRequestUploadToken`.

## `presentation_set_current(presentation_id: str)`

BBB mutation: `presentationSetCurrent`.

## `presentation_set_downloadable(presentation_id: str, downloadable: bool, file_state_type: str)`

BBB mutation: `presentationSetDownloadable`.

## `presentation_set_page(presentation_id: str, page_id: str)`

BBB mutation: `presentationSetPage`.

## `presentation_set_page_infinite_whiteboard(infinite_whiteboard: bool, page_id: str)`

BBB mutation: `presentationSetPageInfiniteWhiteboard`.

## `presentation_set_upload_completion_notified(presentation_id: str)`

BBB mutation: `presentationSetUploadCompletionNotified`.

## `user_set_whiteboard_write_access(user_ids: list[str] | None = None, all_users: bool, whiteboard_write_access: bool)`

BBB mutation: `userSetWhiteboardWriteAccess`.

## `presentation_set_zoom(presentation_id: str, page_id: str, page_num: int, x_offset: float, y_offset: float, width_ratio: float, height_ratio: float)`

BBB mutation: `presentationSetZoom`.

## `shared_notes_set_pinned(shared_notes_ext_id: str, pinned: bool)`

BBB mutation: `sharedNotesSetPinned`.

## `timer_activate(stopwatch: bool, running: bool, time: int, track: str | None = None)`

BBB mutation: `timerActivate`.

## `timer_deactivate()`

BBB mutation: `timerDeactivate`.

## `timer_reset()`

BBB mutation: `timerReset`.

## `timer_set_song_track(track: str)`

BBB mutation: `timerSetSongTrack`.

## `timer_set_time(time: int)`

BBB mutation: `timerSetTime`.

## `timer_start()`

BBB mutation: `timerStart`.

## `timer_stop()`

BBB mutation: `timerStop`.

## `timer_switch_mode(stopwatch: bool)`

BBB mutation: `timerSwitchMode`.

## `user_eject_cameras(user_id: str)`

BBB mutation: `userEjectCameras`.

## `user_eject_from_meeting(user_id: str, ban_user: bool)`

BBB mutation: `userEjectFromMeeting`.

## `user_eject_from_voice(user_id: str, ban_user: bool | None = None)`

BBB mutation: `userEjectFromVoice`.

## `user_join_meeting(auth_token: str, client_type: str)`

BBB mutation: `userJoinMeeting`.

## `user_leave_meeting()`

BBB mutation: `userLeaveMeeting`.

## `user_send_activity_sign()`

BBB mutation: `userSendActivitySign`.

## `user_set_away(away: bool)`

BBB mutation: `userSetAway`.

## `user_set_camera_pinned(user_id: str, pinned: bool)`

BBB mutation: `userSetCameraPinned`.

## `user_set_caption_locale(locale: str, provider: str)`

BBB mutation: `userSetCaptionLocale`.

## `user_set_client_settings(user_client_settings_json: Any)`

BBB mutation: `userSetClientSettings`.

## `user_set_connection_alive(client_session_u_u_i_d: str, network_rtt_in_ms: float, application_rtt_in_ms: float | None = None, trace_log: str | None = None)`

BBB mutation: `userSetConnectionAlive`.

## `user_set_deafened(user_id: str, deafened: bool)`

BBB mutation: `userSetDeafened`.

## `user_set_emoji_status(emoji: str)`

BBB mutation: `userSetEmojiStatus`.

## `user_set_exit_reason(exit_reason: str)`

BBB mutation: `userSetExitReason`.

## `user_set_listen_only_input(listen_only_input_device: bool)`

BBB mutation: `userSetListenOnlyInput`.

## `user_set_locked(user_id: str, locked: bool)`

BBB mutation: `userSetLocked`.

## `user_set_muted(user_id: str | None = None, muted: bool)`

BBB mutation: `userSetMuted`.

## `user_unmute_request_answer(user_id: str)`

BBB mutation: `userUnmuteRequestAnswer`.

## `user_set_presenter(user_id: str)`

BBB mutation: `userSetPresenter`.

## `user_set_raise_hand(raise_hand: bool, user_id: str | None = None)`

BBB mutation: `userSetRaiseHand`.

## `user_set_reaction_emoji(reaction_emoji: str)`

BBB mutation: `userSetReactionEmoji`.

## `user_set_role(user_id: str, role: str)`

BBB mutation: `userSetRole`.

## `user_set_speech_locale(locale: str, provider: str)`

BBB mutation: `userSetSpeechLocale`.

## `user_set_speech_options(partial_utterances: bool, min_utterance_length: float)`

BBB mutation: `userSetSpeechOptions`.

## `user_set_talking(talking: bool)`

BBB mutation: `userSetTalking`.

## `user_set_user_lock_settings(user_id: str, disable_pub_chat: bool)`

BBB mutation: `userSetUserLockSettings`.

## `user_third_party_info_resquest(external_user_id: str)`

BBB mutation: `userThirdPartyInfoResquest`.

## `user_transfer_voice_to_meeting(from_meeting_id: str, to_meeting_id: str)`

BBB mutation: `userTransferVoiceToMeeting`.

## `user_set_presenter_request(requested_presenter: bool, user_id: str | None = None, approved: bool | None = None)`

BBB mutation: `userSetPresenterRequest`.
