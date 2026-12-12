"""Generated from BigBlueButton GraphQL schema source; do not edit by hand."""
from __future__ import annotations
from typing import Any, NotRequired, TypedDict

SCHEMA_VERSION = '4.0.7'
SOURCE_FILE = 'bbb-graphql-schema.md'
TABLES = ('meeting', 'user_current', 'chat_message_private', 'chat_message_public', 'user', 'pres_annotation_curr', 'pres_annotation_history_curr', 'user_camera', 'breakoutRoom_user', 'chat_user', 'meeting_componentFlags', 'pres_page', 'pres_page_curr', 'user_clientSettings', 'user_voice', 'meeting_lockSettings', 'poll', 'poll_option', 'poll_response', 'poll_user', 'breakoutRoom', 'timer', 'pres_page_cursor', 'pres_presentation', 'caption_activeLocales', 'meeting_usersPolicies', 'chat', 'pluginDataChannelEntry', 'pluginDataChannelEntry_public', 'user_connectionStatus', 'current_time', 'externalVideo', 'layout', 'meeting_breakoutPolicies', 'meeting_group', 'user_guest', 'meeting_recording', 'meeting_recordingPolicies', 'meeting_voiceSettings', 'user_typing_private', 'user_typing_public', 'pres_page_writers', 'screenshare', 'sharedNotes', 'user_connectionStatusHistory', 'user_connectionStatusReport', 'user_reaction', 'user_welcomeMsgs', 'meeting_clientSettings', 'caption', 'meeting_learningDashboard', 'meeting_clientPluginSettings', 'pollUserCurrent', 'pres_presentation_uploadToken', 'user_metadata', 'user_voice_activity', 'notification', 'user_transcriptionError', 'plugin', 'user_presenceLog', 'breakoutRoom_createdLatest', 'user_livekit_room', 'user_session', 'user_session_current')
TYPES = ('meeting', 'user_current', 'chat_message_private', 'chat_message_public', 'user', 'pres_annotation_curr', 'pres_annotation_history_curr', 'user_camera', 'breakoutRoom_user', 'chat_user', 'meeting_componentFlags', 'pres_page', 'pres_page_curr', 'user_clientSettings', 'user_voice', 'meeting_lockSettings', 'poll', 'poll_option', 'poll_response', 'poll_user', 'breakoutRoom', 'timer', 'pres_page_cursor', 'pres_presentation', 'caption_activeLocales', 'meeting_usersPolicies', 'chat', 'pluginDataChannelEntry', 'pluginDataChannelEntry_public', 'user_connectionStatus', 'current_time', 'externalVideo', 'layout', 'meeting_breakoutPolicies', 'meeting_group', 'user_guest', 'meeting_recording', 'meeting_recordingPolicies', 'meeting_voiceSettings', 'user_typing_private', 'user_typing_public', 'pres_page_writers', 'screenshare', 'sharedNotes', 'user_connectionStatusHistory', 'user_connectionStatusReport', 'user_reaction', 'user_welcomeMsgs', 'meeting_clientSettings', 'caption', 'meeting_learningDashboard', 'meeting_clientPluginSettings', 'pollUserCurrent', 'pres_presentation_uploadToken', 'user_metadata', 'user_voice_activity', 'notification', 'user_transcriptionError', 'plugin', 'user_presenceLog', 'breakoutRoom_createdLatest', 'user_livekit_room', 'user_session', 'user_session_current', 'breakoutroom_activity', 'breakoutRoom_assignedUser', 'breakoutRoom_commonProperties', 'breakoutRoom_lastJoinedRoom', 'breakoutRoom_participant', 'breakoutRoom_user_activity', 'breakoutRoom_user_summary', 'caption_history', 'chat_message_reaction', 'mediaGroup', 'pluginDataChannelEntry_private', 'user_breakoutRoom_lastAssignedRoom', 'user_breakoutRoom_lastJoinedRoom', 'user_current_breakoutRoom_lastAssignedRoom', 'user_current_breakoutRoom_lastJoinedRoom', 'user_current_camera', 'user_lockSettings', 'user_mediaGroup', 'user_ref', 'user_whiteboardCursorAccess', 'user_whiteboardWriteAccess')
TABLE_RELATIONSHIPS = {'meeting': ('breakoutPolicies', 'clientSettings', 'chat', 'componentsFlags', 'externalVideo', 'groups', 'layout', 'learningDashboard', 'lockSettings', 'polls', 'recording', 'recordingPolicies', 'screenshare', 'timer', 'usersPolicies', 'voiceSettings', 'breakoutRoomsCommonProperties'), 'user_current': ('breakoutRooms', 'cameras', 'chats', 'connectionStatus', 'guestStatusDetails', 'lastBreakoutRoom', 'lastBreakoutRoomAssigned', 'livekitRooms', 'meeting', 'presPagesWritable', 'sessionCurrent', 'transcriptionError', 'userClientSettings', 'userLockSettings', 'userMetadata', 'voice', 'welcomeMsgs', 'breakoutRoomsSummary'), 'chat_message_private': ('deletedBy', 'reactions', 'replyToMessage', 'user'), 'chat_message_public': ('deletedBy', 'reactions', 'replyToMessage', 'user'), 'user': ('cameras', 'connectionStatus', 'lastBreakoutRoom', 'lastBreakoutRoomAssigned', 'meeting', 'presPagesWritable', 'userLockSettings', 'voice'), 'pres_annotation_curr': ('user',), 'pres_annotation_history_curr': ('user',), 'user_camera': ('user', 'voice'), 'breakoutRoom_user': (), 'chat_user': ('user',), 'meeting_componentFlags': (), 'pres_page': ('presentation',), 'pres_page_curr': (), 'user_clientSettings': (), 'user_voice': ('user',), 'meeting_lockSettings': (), 'poll': ('options', 'responses', 'userCurrent', 'users'), 'poll_option': (), 'poll_response': (), 'poll_user': ('user',), 'breakoutRoom': ('assignedUsers', 'participants', 'activities'), 'timer': (), 'pres_page_cursor': ('user',), 'pres_presentation': ('pages',), 'caption_activeLocales': ('userOwner',), 'meeting_usersPolicies': (), 'chat': ('participant', 'pinnedBy'), 'pluginDataChannelEntry': ('creator',), 'pluginDataChannelEntry_public': (), 'user_connectionStatus': ('user', 'history'), 'current_time': (), 'externalVideo': (), 'layout': (), 'meeting_breakoutPolicies': (), 'meeting_group': (), 'user_guest': ('user',), 'meeting_recording': (), 'meeting_recordingPolicies': (), 'meeting_voiceSettings': (), 'user_typing_private': ('user',), 'user_typing_public': ('user',), 'pres_page_writers': ('user',), 'screenshare': (), 'sharedNotes': (), 'user_connectionStatusHistory': ('user',), 'user_connectionStatusReport': ('user',), 'user_reaction': ('user',), 'user_welcomeMsgs': (), 'meeting_clientSettings': (), 'caption': ('user',), 'meeting_learningDashboard': (), 'meeting_clientPluginSettings': (), 'pollUserCurrent': (), 'pres_presentation_uploadToken': (), 'user_metadata': (), 'user_voice_activity': ('user',), 'notification': (), 'user_transcriptionError': (), 'plugin': (), 'user_presenceLog': (), 'breakoutRoom_createdLatest': (), 'user_livekit_room': (), 'user_session': (), 'user_session_current': (), 'breakoutroom_activity': (), 'breakoutRoom_assignedUser': ('user',), 'breakoutRoom_commonProperties': (), 'breakoutRoom_lastJoinedRoom': (), 'breakoutRoom_participant': ('user', 'activities'), 'breakoutRoom_user_activity': (), 'breakoutRoom_user_summary': (), 'caption_history': ('user',), 'chat_message_reaction': ('user',), 'mediaGroup': ('meeting',), 'pluginDataChannelEntry_private': ('creator',), 'user_breakoutRoom_lastAssignedRoom': (), 'user_breakoutRoom_lastJoinedRoom': (), 'user_current_breakoutRoom_lastAssignedRoom': (), 'user_current_breakoutRoom_lastJoinedRoom': (), 'user_current_camera': (), 'user_lockSettings': (), 'user_mediaGroup': ('group', 'user'), 'user_ref': (), 'user_whiteboardCursorAccess': (), 'user_whiteboardWriteAccess': ()}
TABLE_RELATIONSHIP_TYPES = {'meeting': {'breakoutPolicies': 'meeting_breakoutPolicies', 'clientSettings': 'meeting_clientSettings', 'chat': 'meeting_chat', 'componentsFlags': 'meeting_componentFlags', 'externalVideo': 'externalVideo', 'groups': 'meeting_group', 'layout': 'layout', 'learningDashboard': 'meeting_learningDashboard', 'lockSettings': 'meeting_lockSettings', 'polls': 'poll', 'recording': 'meeting_recording', 'recordingPolicies': 'meeting_recordingPolicies', 'screenshare': 'screenshare', 'timer': 'timer', 'usersPolicies': 'meeting_usersPolicies', 'voiceSettings': 'meeting_voiceSettings', 'breakoutRoomsCommonProperties': 'breakoutRoom_commonProperties'}, 'user_current': {'breakoutRooms': 'breakoutRoom', 'cameras': 'user_current_camera', 'chats': 'chat', 'connectionStatus': 'user_connectionStatus', 'guestStatusDetails': 'user_guest', 'lastBreakoutRoom': 'user_current_breakoutRoom_lastJoinedRoom', 'lastBreakoutRoomAssigned': 'user_current_breakoutRoom_lastAssignedRoom', 'livekitRooms': 'user_livekit_room', 'meeting': 'meeting', 'presPagesWritable': 'pres_page_writers', 'sessionCurrent': 'user_session_current', 'transcriptionError': 'user_transcriptionError', 'userClientSettings': 'user_clientSettings', 'userLockSettings': 'user_lockSettings', 'userMetadata': 'user_metadata', 'voice': 'user_voice', 'welcomeMsgs': 'user_welcomeMsgs', 'breakoutRoomsSummary': 'breakoutRoom_user_summary'}, 'chat_message_private': {'deletedBy': 'user_ref', 'reactions': 'chat_message_reaction', 'replyToMessage': 'chat_message_private', 'user': 'user_ref'}, 'chat_message_public': {'deletedBy': 'user_ref', 'reactions': 'chat_message_reaction', 'replyToMessage': 'chat_message_public', 'user': 'user_ref'}, 'user': {'cameras': 'user_camera', 'connectionStatus': 'user_connectionStatus', 'lastBreakoutRoom': 'user_breakoutRoom_lastJoinedRoom', 'lastBreakoutRoomAssigned': 'user_breakoutRoom_lastAssignedRoom', 'meeting': 'meeting', 'presPagesWritable': 'pres_page_writers', 'userLockSettings': 'user_lockSettings', 'voice': 'user_voice'}, 'pres_annotation_curr': {'user': 'user_ref'}, 'pres_annotation_history_curr': {'user': 'user_ref'}, 'user_camera': {'user': 'user_ref', 'voice': 'user_voice'}, 'breakoutRoom_user': {}, 'chat_user': {'user': 'user_ref'}, 'meeting_componentFlags': {}, 'pres_page': {'presentation': 'pres_presentation'}, 'pres_page_curr': {}, 'user_clientSettings': {}, 'user_voice': {'user': 'user_ref'}, 'meeting_lockSettings': {}, 'poll': {'options': 'poll_option', 'responses': 'poll_response', 'userCurrent': 'pollUserCurrent', 'users': 'poll_user'}, 'poll_option': {}, 'poll_response': {}, 'poll_user': {'user': 'user_ref'}, 'breakoutRoom': {'assignedUsers': 'breakoutRoom_assignedUser', 'participants': 'breakoutRoom_participant', 'activities': 'breakoutroom_activity'}, 'timer': {}, 'pres_page_cursor': {'user': 'user_ref'}, 'pres_presentation': {'pages': 'pres_page'}, 'caption_activeLocales': {'userOwner': 'user_ref'}, 'meeting_usersPolicies': {}, 'chat': {'participant': 'user_ref', 'pinnedBy': 'user_ref'}, 'pluginDataChannelEntry': {'creator': 'User'}, 'pluginDataChannelEntry_public': {}, 'user_connectionStatus': {'user': 'user_ref', 'history': 'user_connectionStatusHistory'}, 'current_time': {}, 'externalVideo': {}, 'layout': {}, 'meeting_breakoutPolicies': {}, 'meeting_group': {}, 'user_guest': {'user': 'user_ref'}, 'meeting_recording': {}, 'meeting_recordingPolicies': {}, 'meeting_voiceSettings': {}, 'user_typing_private': {'user': 'user_ref'}, 'user_typing_public': {'user': 'user_ref'}, 'pres_page_writers': {'user': 'User'}, 'screenshare': {}, 'sharedNotes': {}, 'user_connectionStatusHistory': {'user': 'user_ref'}, 'user_connectionStatusReport': {'user': 'user_ref'}, 'user_reaction': {'user': 'user_ref'}, 'user_welcomeMsgs': {}, 'meeting_clientSettings': {}, 'caption': {'user': 'user_ref'}, 'meeting_learningDashboard': {}, 'meeting_clientPluginSettings': {}, 'pollUserCurrent': {}, 'pres_presentation_uploadToken': {}, 'user_metadata': {}, 'user_voice_activity': {'user': 'user_ref'}, 'notification': {}, 'user_transcriptionError': {}, 'plugin': {}, 'user_presenceLog': {}, 'breakoutRoom_createdLatest': {}, 'user_livekit_room': {}, 'user_session': {}, 'user_session_current': {}, 'breakoutroom_activity': {}, 'breakoutRoom_assignedUser': {'user': 'user_ref'}, 'breakoutRoom_commonProperties': {}, 'breakoutRoom_lastJoinedRoom': {}, 'breakoutRoom_participant': {'user': 'user_ref', 'activities': 'breakoutRoom_user_activity'}, 'breakoutRoom_user_activity': {}, 'breakoutRoom_user_summary': {}, 'caption_history': {'user': 'user_ref'}, 'chat_message_reaction': {'user': 'user_ref'}, 'mediaGroup': {'meeting': 'meeting'}, 'pluginDataChannelEntry_private': {'creator': 'user_ref'}, 'user_breakoutRoom_lastAssignedRoom': {}, 'user_breakoutRoom_lastJoinedRoom': {}, 'user_current_breakoutRoom_lastAssignedRoom': {}, 'user_current_breakoutRoom_lastJoinedRoom': {}, 'user_current_camera': {}, 'user_lockSettings': {}, 'user_mediaGroup': {'group': 'mediaGroup', 'user': 'user_ref'}, 'user_ref': {}, 'user_whiteboardCursorAccess': {}, 'user_whiteboardWriteAccess': {}}
TABLE_FIELDS = {
    'meeting': ('audioBridge', 'bannerColor', 'bannerText', 'cameraBridge', 'createdAt', 'createdTime', 'customDarkLogoUrl', 'customLogoUrl', 'disabledFeatures', 'durationInSeconds', 'endWhenNoModerator', 'endWhenNoModeratorDelayInMinutes', 'ended', 'endedAt', 'endedBy', 'endedByUserName', 'endedReasonCode', 'extId', 'isBreakout', 'loginUrl', 'logoutUrl', 'maxPinnedCameras', 'meetingCameraCap', 'meetingId', 'name', 'notifyRecordingAppend', 'notifyRecordingIsOn', 'presentationUploadExternalDescription', 'presentationUploadExternalUrl', 'screenShareBridge'),
    'user_current': ('authToken', 'authed', 'avatar', 'away', 'banned', 'bot', 'captionLocale', 'clientType', 'color', 'currentlyInMeeting', 'disconnected', 'echoTestRunningAt', 'ejectReason', 'ejectReasonCode', 'ejected', 'enforceLayout', 'expired', 'extId', 'firstName', 'firstNameSortable', 'guest', 'guestStatus', 'whiteboardWriteAccess', 'inactivityWarningDisplay', 'inactivityWarningTimeoutSecs', 'isDialIn', 'isModerator', 'isRunningEchoTest', 'isSharingCamera', 'joinErrorCode', 'joinErrorMessage', 'joined', 'lastFloorTime', 'lastName', 'lastNameSortable', 'locked', 'loggedOut', 'logoutUrl', 'mobile', 'name', 'nameSortable', 'pinned', 'pinnedTime', 'presenter', 'raiseHand', 'reactionEmoji', 'registeredAt', 'registeredOn', 'role', 'speechLocale', 'userId', 'webcamBackground', 'requestedUnmuteByMod', 'requestedPresenter'),
    'chat_message_private': ('chatEmphasizedText', 'chatId', 'correlationId', 'createdAt', 'deletedAt', 'editedAt', 'message', 'messageAsHtml', 'messageId', 'messageMetadata', 'messageSequence', 'messageType', 'recipientHasSeen', 'senderId', 'senderName', 'senderRole'),
    'chat_message_public': ('chatEmphasizedText', 'chatId', 'correlationId', 'createdAt', 'deletedAt', 'editedAt', 'message', 'messageAsHtml', 'messageId', 'messageMetadata', 'messageSequence', 'messageType', 'senderId', 'senderName', 'senderRole'),
    'user': ('authed', 'avatar', 'away', 'awayTime', 'banned', 'bot', 'captionLocale', 'clientType', 'color', 'currentlyInMeeting', 'disconnected', 'expired', 'extId', 'firstName', 'firstNameSortable', 'guest', 'guestStatus', 'whiteboardWriteAccess', 'isDialIn', 'isModerator', 'isRunningEchoTest', 'isSharingCamera', 'joined', 'lastFloorTime', 'lastName', 'lastNameSortable', 'locked', 'loggedOut', 'mobile', 'name', 'nameSortable', 'pinned', 'pinnedTime', 'presenter', 'raiseHand', 'raiseHandTime', 'reactionEmoji', 'registeredAt', 'registeredOn', 'role', 'speechLocale', 'userId', 'requestedPresenter', 'meetingId'),
    'pres_annotation_curr': ('annotationId', 'annotationInfo', 'lastUpdatedAt', 'pageId', 'presentationId', 'userId'),
    'pres_annotation_history_curr': ('annotationId', 'annotationInfo', 'pageId', 'presentationId', 'updatedAt', 'userId'),
    'user_camera': ('contentType', 'hasAudio', 'showAsContent', 'streamId', 'userId', 'meetingId'),
    'breakoutRoom_user': ('assignedAt', 'breakoutRoomMeetingId', 'inviteDismissedAt', 'joinURL', 'joinedAt'),
    'chat_user': ('chatId', 'lastSeenAt', 'lastTypingAt', 'meetingId', 'userId'),
    'meeting_componentFlags': ('hasBreakoutRoom', 'hasCameraAsContent', 'hasCaption', 'hasCurrentPresentation', 'hasExternalVideo', 'hasPoll', 'hasScreenshare', 'hasTimer', 'isSharedNotesPinned', 'showRemainingTime', 'hasScreenshareAsContent', 'hasSharedNotes'),
    'pres_page': ('content', 'height', 'heightRatio', 'infiniteWhiteboard', 'isCurrentPage', 'num', 'pageId', 'presentationId', 'scaledHeight', 'scaledViewBoxHeight', 'scaledViewBoxWidth', 'scaledWidth', 'slideRevealed', 'urlsJson', 'viewBoxHeight', 'viewBoxWidth', 'width', 'widthRatio', 'xOffset', 'yOffset', 'fitToWidth'),
    'pres_page_curr': ('content', 'downloadFileExtension', 'downloadFileUri', 'downloadable', 'height', 'heightRatio', 'infiniteWhiteboard', 'isCurrentPage', 'isDefaultPresentation', 'nextPagesSvg', 'num', 'pageId', 'presentationFilenameConverted', 'presentationId', 'presentationName', 'removable', 'scaledHeight', 'scaledViewBoxHeight', 'scaledViewBoxWidth', 'scaledWidth', 'slideRevealed', 'totalPages', 'urlsJson', 'viewBoxHeight', 'viewBoxWidth', 'width', 'widthRatio', 'xOffset', 'yOffset', 'fitToWidth'),
    'user_clientSettings': ('userClientSettingsJson', 'userId'),
    'user_voice': ('callerNum', 'callingWith', 'endTime', 'floor', 'joined', 'lastFloorTime', 'listenOnly', 'muted', 'listenOnlyInputDevice', 'deafened', 'spoke', 'startTime', 'talking', 'userId', 'voiceConf', 'voiceUserId', 'callerName'),
    'meeting_lockSettings': ('disableCam', 'disableMic', 'disableNotes', 'disablePrivateChat', 'disablePublicChat', 'hasActiveLockSetting', 'hideUserList', 'hideViewersAnnotation', 'hideViewersCursor', 'lockOnJoin', 'lockOnJoinConfigurable', 'webcamsOnlyForModerator', 'presenterPolicy'),
    'poll': ('createdAt', 'ended', 'multipleResponses', 'numResponders', 'ownerId', 'pollId', 'published', 'publishedAt', 'publishedShowingAnswer', 'questionText', 'quiz', 'secret', 'type'),
    'poll_option': ('optionDesc', 'optionId', 'pollId'),
    'poll_response': ('optionId', 'optionDesc', 'correctOption', 'optionResponsesCount', 'pollId', 'pollResponsesCount', 'questionText', 'type'),
    'poll_user': ('optionDescIds', 'optionIds', 'pollId', 'questionText', 'responded', 'type', 'userId'),
    'breakoutRoom': ('assignedAt', 'breakoutRoomMeetingId', 'durationInSeconds', 'endedAt', 'freeJoin', 'hasJoined', 'inviteDismissedAt', 'isDefaultName', 'isLastAssignedRoom', 'isUserCurrentlyInRoom', 'joinURL', 'name', 'sendInvitationToModerators', 'sequence', 'shortName', 'showInvitation', 'startedAt'),
    'timer': ('accumulated', 'active', 'elapsed', 'running', 'songTrack', 'startedAt', 'stopwatch', 'time'),
    'pres_page_cursor': ('isCurrentPage', 'lastUpdatedAt', 'pageId', 'presentationId', 'userId', 'xPercent', 'yPercent', 'meetingId'),
    'pres_presentation': ('createdAt', 'current', 'downloadFileExtension', 'downloadFileUri', 'downloadable', 'exportToChatCurrentPage', 'exportToChatHasError', 'exportToChatInProgress', 'exportToChatStatus', 'filenameConverted', 'isDefault', 'name', 'presentationId', 'removable', 'uploadCompletionNotified', 'totalPages', 'totalPagesUploaded', 'uploadCompleted', 'uploadErrorDetailsJson', 'uploadErrorMsgKey', 'uploadInProgress', 'uploadTemporaryId', 'uploadUserId', 'firstPageThumbnailUrl'),
    'caption_activeLocales': ('captionType', 'locale'),
    'meeting_usersPolicies': ('allowModsToEjectCameras', 'allowModsToUnmuteUsers', 'allowPromoteGuestToModerator', 'authenticatedGuest', 'guestLobbyMessage', 'guestPolicy', 'maxUserConcurrentAccesses', 'maxUsers', 'meetingLayout', 'moderatorsCanMuteAudio', 'moderatorsCanUnmuteAudio', 'userCameraCap', 'webcamsOnlyForModerator', 'multiUserWhiteboardEnabled', 'requireUserConsentBeforeUnmuting'),
    'chat': ('chatId', 'lastSeenAt', 'participantId', 'public', 'totalMessages', 'totalUnread', 'visible', 'pinnedMessageId', 'pinnedByUserId', 'pinnedAt', 'lastMessage', 'lastMessageAt', 'lastMessageDeletedByName'),
    'pluginDataChannelEntry': ('channelName', 'createdAt', 'createdBy', 'entryId', 'payloadJson', 'pluginName', 'subChannelName', 'toRoles'),
    'pluginDataChannelEntry_public': ('channelName', 'createdAt', 'createdBy', 'entryId', 'payloadJson', 'pluginName', 'subChannelName', 'toRoles', 'updatedAt'),
    'user_connectionStatus': ('connectionAliveAt', 'meetingId', 'networkRttInMs', 'status', 'statusUpdatedAt', 'userId', 'sessionToken', 'clientSessionUUID', 'applicationRttInMs', 'traceLog'),
    'current_time': ('currentTimeMillis', 'currentTimestamp'),
    'externalVideo': ('externalVideoId', 'externalVideoUrl', 'playerCurrentTime', 'playerPlaybackRate', 'playerPlaying', 'startedSharingAt', 'stoppedSharingAt', 'updatedAt'),
    'layout': ('cameraDockAspectRatio', 'cameraDockIsResizing', 'cameraDockPlacement', 'cameraWithFocus', 'currentLayoutType', 'presentationMinimized', 'propagateLayout', 'updatedAt', 'screenshareAsContent', 'setByUserId'),
    'meeting_breakoutPolicies': ('breakoutRooms', 'captureNotes', 'captureNotesFilename', 'captureSlides', 'captureSlidesFilename', 'freeJoin', 'parentId', 'privateChatEnabled', 'record', 'sequence', 'parentMeetingId'),
    'meeting_group': ('groupId', 'groupIndex', 'name', 'usersExtId'),
    'user_guest': ('guestLobbyMessage', 'guestStatus', 'isAllowed', 'isDenied', 'isWaiting', 'positionInWaitingQueue', 'userId'),
    'meeting_recording': ('isRecording', 'previousRecordedTimeInSeconds', 'startedAt', 'startedBy', 'stoppedAt', 'stoppedBy'),
    'meeting_recordingPolicies': ('allowStartStopRecording', 'autoStartRecording', 'keepEvents', 'record'),
    'meeting_voiceSettings': ('dialNumber', 'muteOnStart', 'telVoice', 'voiceConf'),
    'user_typing_private': ('chatId', 'lastTypingAt', 'startedTypingAt', 'userId'),
    'user_typing_public': ('chatId', 'lastTypingAt', 'startedTypingAt', 'userId'),
    'pres_page_writers': ('isCurrentPage', 'pageId', 'presentationId', 'userId'),
    'screenshare': ('contentType', 'hasAudio', 'screenshareConf', 'screenshareId', 'startedAt', 'stoppedAt', 'stream', 'vidHeight', 'vidWidth', 'voiceConf'),
    'sharedNotes': ('lastUpdatedAt', 'model', 'name', 'padId', 'pinned', 'sharedNotesExtId'),
    'user_connectionStatusHistory': ('networkRttInMs', 'status', 'statusUpdatedAt', 'userId'),
    'user_connectionStatusReport': ('clientNotResponding', 'connectionAliveAt', 'currentStatus', 'lastUnstableStatus', 'lastUnstableStatusAt', 'userId', 'meetingId'),
    'user_reaction': ('createdAt', 'expiresAt', 'reactionEmoji', 'userId'),
    'user_welcomeMsgs': ('welcomeMsg', 'welcomeMsgForModerators'),
    'meeting_clientSettings': ('clientSettingsJson',),
    'caption': ('captionId', 'captionText', 'captionType', 'createdAt', 'locale', 'userId'),
    'meeting_learningDashboard': ('learningDashboardAccessToken',),
    'meeting_clientPluginSettings': ('name', 'settings'),
    'pollUserCurrent': ('responded',),
    'pres_presentation_uploadToken': ('presentationId', 'uploadTemporaryId', 'uploadToken'),
    'user_metadata': ('parameter', 'value'),
    'user_voice_activity': ('endTime', 'meetingId', 'muted', 'startTime', 'talking', 'userId', 'voiceActivityAt'),
    'notification': ('createdAt', 'icon', 'isSingleUserNotification', 'messageDescription', 'messageId', 'messageValues', 'notificationType', 'role'),
    'user_transcriptionError': ('errorCode', 'errorMessage', 'lastUpdatedAt'),
    'plugin': ('javascriptEntrypointIntegrity', 'javascriptEntrypointUrl', 'name', 'loggerSettings', 'localesBaseUrl', 'loadFailureReason', 'loadFailureSource'),
    'user_presenceLog': ('currentlyInMeeting', 'extId', 'isModerator', 'userId'),
    'breakoutRoom_createdLatest': ('breakoutRoomMeetingId', 'captureNotes', 'captureSlides', 'createdAt', 'durationInSeconds', 'endedAt', 'freeJoin', 'isDefaultName', 'name', 'sendInvitationToModerators', 'sequence', 'shortName', 'startedAt'),
    'user_livekit_room': ('roomName', 'purpose', 'token'),
    'user_session': ('connectionsAlive', 'enforceLayout', 'sessionName', 'sessionToken'),
    'user_session_current': ('enforceLayout', 'sessionName', 'sessionToken'),
    'breakoutroom_activity': ('activityName', 'bucketTime', 'total'),
    'breakoutRoom_assignedUser': ('userId', 'isLastAssignedRoom', 'assignedAt', 'inviteDismissedAt', 'isLastJoinedRoom', 'hasJoined', 'joinedAt', 'isUserCurrentlyInRoom'),
    'breakoutRoom_commonProperties': ('captureNotes', 'captureSlides', 'durationInSeconds', 'freeJoin', 'sendInvitationToModerators', 'startedAt'),
    'breakoutRoom_lastJoinedRoom': ('breakoutRoomMeetingId', 'isDefaultName', 'isUserCurrentlyInRoom', 'sequence', 'shortName', 'userId'),
    'breakoutRoom_participant': ('isAudioOnly', 'userId'),
    'breakoutRoom_user_activity': ('activityName', 'breakoutRoomMeetingId', 'bucketTime', 'count'),
    'breakoutRoom_user_summary': ('totalOfBreakoutRooms', 'totalOfIsUserCurrentlyInRoom', 'totalOfShowInvitation', 'totalOfJoinURL'),
    'caption_history': ('createdAt', 'captionText', 'captionId', 'userId', 'captionType', 'locale'),
    'chat_message_reaction': ('createdAt', 'reactionEmoji', 'userId'),
    'mediaGroup': ('groupId', 'mediaType', 'locked', 'record', 'createdBy'),
    'pluginDataChannelEntry_private': ('createdAt', 'pluginName', 'subChannelName', 'channelName', 'entryId', 'payloadJson', 'createdBy', 'updatedAt', 'toRoles'),
    'user_breakoutRoom_lastAssignedRoom': ('breakoutRoomMeetingId', 'isDefaultName', 'isUserCurrentlyInRoom', 'sequence', 'shortName', 'userId'),
    'user_breakoutRoom_lastJoinedRoom': ('breakoutRoomMeetingId', 'isDefaultName', 'isUserCurrentlyInRoom', 'sequence', 'shortName', 'userId'),
    'user_current_breakoutRoom_lastAssignedRoom': ('breakoutRoomMeetingId', 'isDefaultName', 'isUserCurrentlyInRoom', 'sequence', 'shortName', 'userId'),
    'user_current_breakoutRoom_lastJoinedRoom': ('breakoutRoomMeetingId', 'isDefaultName', 'isUserCurrentlyInRoom', 'sequence', 'shortName', 'userId'),
    'user_current_camera': ('contentType', 'hasAudio', 'showAsContent', 'streamId', 'userId'),
    'user_lockSettings': ('disablePublicChat',),
    'user_mediaGroup': ('groupId', 'userId', 'sender', 'receiver', 'active', 'mediaType', 'createdAt'),
    'user_ref': ('authed', 'avatar', 'away', 'banned', 'captionLocale', 'clientType', 'color', 'disconnected', 'expired', 'extId', 'guest', 'guestStatus', 'whiteboardWriteAccess', 'isDialIn', 'isModerator', 'currentlyInMeeting', 'joined', 'locked', 'loggedOut', 'mobile', 'name', 'nameSortable', 'firstName', 'firstNameSortable', 'lastName', 'lastNameSortable', 'pinned', 'pinnedTime', 'presenter', 'raiseHand', 'reactionEmoji', 'registeredOn', 'role', 'speechLocale', 'userId'),
    'user_whiteboardCursorAccess': ('isModerator', 'meetingId', 'name', 'presenter', 'userId'),
    'user_whiteboardWriteAccess': ('isModerator', 'name', 'presenter', 'userId'),
}
TABLE_EVENTS = ('table_meeting_changed', 'table_user_current_changed', 'table_chat_message_private_changed', 'table_chat_message_public_changed', 'table_user_changed', 'table_pres_annotation_curr_changed', 'table_pres_annotation_history_curr_changed', 'table_user_camera_changed', 'table_breakout_room_user_changed', 'table_chat_user_changed', 'table_meeting_component_flags_changed', 'table_pres_page_changed', 'table_pres_page_curr_changed', 'table_user_client_settings_changed', 'table_user_voice_changed', 'table_meeting_lock_settings_changed', 'table_poll_changed', 'table_poll_option_changed', 'table_poll_response_changed', 'table_poll_user_changed', 'table_breakout_room_changed', 'table_timer_changed', 'table_pres_page_cursor_changed', 'table_pres_presentation_changed', 'table_caption_active_locales_changed', 'table_meeting_users_policies_changed', 'table_chat_changed', 'table_plugin_data_channel_entry_changed', 'table_plugin_data_channel_entry_public_changed', 'table_user_connection_status_changed', 'table_current_time_changed', 'table_external_video_changed', 'table_layout_changed', 'table_meeting_breakout_policies_changed', 'table_meeting_group_changed', 'table_user_guest_changed', 'table_meeting_recording_changed', 'table_meeting_recording_policies_changed', 'table_meeting_voice_settings_changed', 'table_user_typing_private_changed', 'table_user_typing_public_changed', 'table_pres_page_writers_changed', 'table_screenshare_changed', 'table_shared_notes_changed', 'table_user_connection_status_history_changed', 'table_user_connection_status_report_changed', 'table_user_reaction_changed', 'table_user_welcome_msgs_changed', 'table_meeting_client_settings_changed', 'table_caption_changed', 'table_meeting_learning_dashboard_changed', 'table_meeting_client_plugin_settings_changed', 'table_poll_user_current_changed', 'table_pres_presentation_upload_token_changed', 'table_user_metadata_changed', 'table_user_voice_activity_changed', 'table_notification_changed', 'table_user_transcription_error_changed', 'table_plugin_changed', 'table_user_presence_log_changed', 'table_breakout_room_created_latest_changed', 'table_user_livekit_room_changed', 'table_user_session_changed', 'table_user_session_current_changed')

class MeetingRow(TypedDict, total=False):
    audio_bridge: NotRequired[Any]
    banner_color: NotRequired[Any]
    banner_text: NotRequired[Any]
    camera_bridge: NotRequired[Any]
    created_at: NotRequired[Any]
    created_time: NotRequired[Any]
    custom_dark_logo_url: NotRequired[Any]
    custom_logo_url: NotRequired[Any]
    disabled_features: NotRequired[Any]
    duration_in_seconds: NotRequired[Any]
    end_when_no_moderator: NotRequired[Any]
    end_when_no_moderator_delay_in_minutes: NotRequired[Any]
    ended: NotRequired[Any]
    ended_at: NotRequired[Any]
    ended_by: NotRequired[Any]
    ended_by_user_name: NotRequired[Any]
    ended_reason_code: NotRequired[Any]
    ext_id: NotRequired[Any]
    is_breakout: NotRequired[Any]
    login_url: NotRequired[Any]
    logout_url: NotRequired[Any]
    max_pinned_cameras: NotRequired[Any]
    meeting_camera_cap: NotRequired[Any]
    meeting_id: NotRequired[Any]
    name: NotRequired[Any]
    notify_recording_append: NotRequired[Any]
    notify_recording_is_on: NotRequired[Any]
    presentation_upload_external_description: NotRequired[Any]
    presentation_upload_external_url: NotRequired[Any]
    screen_share_bridge: NotRequired[Any]

class UserCurrentRow(TypedDict, total=False):
    auth_token: NotRequired[Any]
    authed: NotRequired[Any]
    avatar: NotRequired[Any]
    away: NotRequired[Any]
    banned: NotRequired[Any]
    bot: NotRequired[Any]
    caption_locale: NotRequired[Any]
    client_type: NotRequired[Any]
    color: NotRequired[Any]
    currently_in_meeting: NotRequired[Any]
    disconnected: NotRequired[Any]
    echo_test_running_at: NotRequired[Any]
    eject_reason: NotRequired[Any]
    eject_reason_code: NotRequired[Any]
    ejected: NotRequired[Any]
    enforce_layout: NotRequired[Any]
    expired: NotRequired[Any]
    ext_id: NotRequired[Any]
    first_name: NotRequired[Any]
    first_name_sortable: NotRequired[Any]
    guest: NotRequired[Any]
    guest_status: NotRequired[Any]
    whiteboard_write_access: NotRequired[Any]
    inactivity_warning_display: NotRequired[Any]
    inactivity_warning_timeout_secs: NotRequired[Any]
    is_dial_in: NotRequired[Any]
    is_moderator: NotRequired[Any]
    is_running_echo_test: NotRequired[Any]
    is_sharing_camera: NotRequired[Any]
    join_error_code: NotRequired[Any]
    join_error_message: NotRequired[Any]
    joined: NotRequired[Any]
    last_floor_time: NotRequired[Any]
    last_name: NotRequired[Any]
    last_name_sortable: NotRequired[Any]
    locked: NotRequired[Any]
    logged_out: NotRequired[Any]
    logout_url: NotRequired[Any]
    mobile: NotRequired[Any]
    name: NotRequired[Any]
    name_sortable: NotRequired[Any]
    pinned: NotRequired[Any]
    pinned_time: NotRequired[Any]
    presenter: NotRequired[Any]
    raise_hand: NotRequired[Any]
    reaction_emoji: NotRequired[Any]
    registered_at: NotRequired[Any]
    registered_on: NotRequired[Any]
    role: NotRequired[Any]
    speech_locale: NotRequired[Any]
    user_id: NotRequired[Any]
    webcam_background: NotRequired[Any]
    requested_unmute_by_mod: NotRequired[Any]
    requested_presenter: NotRequired[Any]

class ChatMessagePrivateRow(TypedDict, total=False):
    chat_emphasized_text: NotRequired[Any]
    chat_id: NotRequired[Any]
    correlation_id: NotRequired[Any]
    created_at: NotRequired[Any]
    deleted_at: NotRequired[Any]
    edited_at: NotRequired[Any]
    message: NotRequired[Any]
    message_as_html: NotRequired[Any]
    message_id: NotRequired[Any]
    message_metadata: NotRequired[Any]
    message_sequence: NotRequired[Any]
    message_type: NotRequired[Any]
    recipient_has_seen: NotRequired[Any]
    sender_id: NotRequired[Any]
    sender_name: NotRequired[Any]
    sender_role: NotRequired[Any]

class ChatMessagePublicRow(TypedDict, total=False):
    chat_emphasized_text: NotRequired[Any]
    chat_id: NotRequired[Any]
    correlation_id: NotRequired[Any]
    created_at: NotRequired[Any]
    deleted_at: NotRequired[Any]
    edited_at: NotRequired[Any]
    message: NotRequired[Any]
    message_as_html: NotRequired[Any]
    message_id: NotRequired[Any]
    message_metadata: NotRequired[Any]
    message_sequence: NotRequired[Any]
    message_type: NotRequired[Any]
    sender_id: NotRequired[Any]
    sender_name: NotRequired[Any]
    sender_role: NotRequired[Any]

class UserRow(TypedDict, total=False):
    authed: NotRequired[Any]
    avatar: NotRequired[Any]
    away: NotRequired[Any]
    away_time: NotRequired[Any]
    banned: NotRequired[Any]
    bot: NotRequired[Any]
    caption_locale: NotRequired[Any]
    client_type: NotRequired[Any]
    color: NotRequired[Any]
    currently_in_meeting: NotRequired[Any]
    disconnected: NotRequired[Any]
    expired: NotRequired[Any]
    ext_id: NotRequired[Any]
    first_name: NotRequired[Any]
    first_name_sortable: NotRequired[Any]
    guest: NotRequired[Any]
    guest_status: NotRequired[Any]
    whiteboard_write_access: NotRequired[Any]
    is_dial_in: NotRequired[Any]
    is_moderator: NotRequired[Any]
    is_running_echo_test: NotRequired[Any]
    is_sharing_camera: NotRequired[Any]
    joined: NotRequired[Any]
    last_floor_time: NotRequired[Any]
    last_name: NotRequired[Any]
    last_name_sortable: NotRequired[Any]
    locked: NotRequired[Any]
    logged_out: NotRequired[Any]
    mobile: NotRequired[Any]
    name: NotRequired[Any]
    name_sortable: NotRequired[Any]
    pinned: NotRequired[Any]
    pinned_time: NotRequired[Any]
    presenter: NotRequired[Any]
    raise_hand: NotRequired[Any]
    raise_hand_time: NotRequired[Any]
    reaction_emoji: NotRequired[Any]
    registered_at: NotRequired[Any]
    registered_on: NotRequired[Any]
    role: NotRequired[Any]
    speech_locale: NotRequired[Any]
    user_id: NotRequired[Any]
    requested_presenter: NotRequired[Any]
    meeting_id: NotRequired[Any]

class PresAnnotationCurrRow(TypedDict, total=False):
    annotation_id: NotRequired[Any]
    annotation_info: NotRequired[Any]
    last_updated_at: NotRequired[Any]
    page_id: NotRequired[Any]
    presentation_id: NotRequired[Any]
    user_id: NotRequired[Any]

class PresAnnotationHistoryCurrRow(TypedDict, total=False):
    annotation_id: NotRequired[Any]
    annotation_info: NotRequired[Any]
    page_id: NotRequired[Any]
    presentation_id: NotRequired[Any]
    updated_at: NotRequired[Any]
    user_id: NotRequired[Any]

class UserCameraRow(TypedDict, total=False):
    content_type: NotRequired[Any]
    has_audio: NotRequired[Any]
    show_as_content: NotRequired[Any]
    stream_id: NotRequired[Any]
    user_id: NotRequired[Any]
    meeting_id: NotRequired[Any]

class BreakoutRoomUserRow(TypedDict, total=False):
    assigned_at: NotRequired[Any]
    breakout_room_meeting_id: NotRequired[Any]
    invite_dismissed_at: NotRequired[Any]
    join_u_r_l: NotRequired[Any]
    joined_at: NotRequired[Any]

class ChatUserRow(TypedDict, total=False):
    chat_id: NotRequired[Any]
    last_seen_at: NotRequired[Any]
    last_typing_at: NotRequired[Any]
    meeting_id: NotRequired[Any]
    user_id: NotRequired[Any]

class MeetingComponentFlagsRow(TypedDict, total=False):
    has_breakout_room: NotRequired[Any]
    has_camera_as_content: NotRequired[Any]
    has_caption: NotRequired[Any]
    has_current_presentation: NotRequired[Any]
    has_external_video: NotRequired[Any]
    has_poll: NotRequired[Any]
    has_screenshare: NotRequired[Any]
    has_timer: NotRequired[Any]
    is_shared_notes_pinned: NotRequired[Any]
    show_remaining_time: NotRequired[Any]
    has_screenshare_as_content: NotRequired[Any]
    has_shared_notes: NotRequired[Any]

class PresPageRow(TypedDict, total=False):
    content: NotRequired[Any]
    height: NotRequired[Any]
    height_ratio: NotRequired[Any]
    infinite_whiteboard: NotRequired[Any]
    is_current_page: NotRequired[Any]
    num: NotRequired[Any]
    page_id: NotRequired[Any]
    presentation_id: NotRequired[Any]
    scaled_height: NotRequired[Any]
    scaled_view_box_height: NotRequired[Any]
    scaled_view_box_width: NotRequired[Any]
    scaled_width: NotRequired[Any]
    slide_revealed: NotRequired[Any]
    urls_json: NotRequired[Any]
    view_box_height: NotRequired[Any]
    view_box_width: NotRequired[Any]
    width: NotRequired[Any]
    width_ratio: NotRequired[Any]
    x_offset: NotRequired[Any]
    y_offset: NotRequired[Any]
    fit_to_width: NotRequired[Any]

class PresPageCurrRow(TypedDict, total=False):
    content: NotRequired[Any]
    download_file_extension: NotRequired[Any]
    download_file_uri: NotRequired[Any]
    downloadable: NotRequired[Any]
    height: NotRequired[Any]
    height_ratio: NotRequired[Any]
    infinite_whiteboard: NotRequired[Any]
    is_current_page: NotRequired[Any]
    is_default_presentation: NotRequired[Any]
    next_pages_svg: NotRequired[Any]
    num: NotRequired[Any]
    page_id: NotRequired[Any]
    presentation_filename_converted: NotRequired[Any]
    presentation_id: NotRequired[Any]
    presentation_name: NotRequired[Any]
    removable: NotRequired[Any]
    scaled_height: NotRequired[Any]
    scaled_view_box_height: NotRequired[Any]
    scaled_view_box_width: NotRequired[Any]
    scaled_width: NotRequired[Any]
    slide_revealed: NotRequired[Any]
    total_pages: NotRequired[Any]
    urls_json: NotRequired[Any]
    view_box_height: NotRequired[Any]
    view_box_width: NotRequired[Any]
    width: NotRequired[Any]
    width_ratio: NotRequired[Any]
    x_offset: NotRequired[Any]
    y_offset: NotRequired[Any]
    fit_to_width: NotRequired[Any]

class UserClientSettingsRow(TypedDict, total=False):
    user_client_settings_json: NotRequired[Any]
    user_id: NotRequired[Any]

class UserVoiceRow(TypedDict, total=False):
    caller_num: NotRequired[Any]
    calling_with: NotRequired[Any]
    end_time: NotRequired[Any]
    floor: NotRequired[Any]
    joined: NotRequired[Any]
    last_floor_time: NotRequired[Any]
    listen_only: NotRequired[Any]
    muted: NotRequired[Any]
    listen_only_input_device: NotRequired[Any]
    deafened: NotRequired[Any]
    spoke: NotRequired[Any]
    start_time: NotRequired[Any]
    talking: NotRequired[Any]
    user_id: NotRequired[Any]
    voice_conf: NotRequired[Any]
    voice_user_id: NotRequired[Any]
    caller_name: NotRequired[Any]

class MeetingLockSettingsRow(TypedDict, total=False):
    disable_cam: NotRequired[Any]
    disable_mic: NotRequired[Any]
    disable_notes: NotRequired[Any]
    disable_private_chat: NotRequired[Any]
    disable_public_chat: NotRequired[Any]
    has_active_lock_setting: NotRequired[Any]
    hide_user_list: NotRequired[Any]
    hide_viewers_annotation: NotRequired[Any]
    hide_viewers_cursor: NotRequired[Any]
    lock_on_join: NotRequired[Any]
    lock_on_join_configurable: NotRequired[Any]
    webcams_only_for_moderator: NotRequired[Any]
    presenter_policy: NotRequired[Any]

class PollRow(TypedDict, total=False):
    created_at: NotRequired[Any]
    ended: NotRequired[Any]
    multiple_responses: NotRequired[Any]
    num_responders: NotRequired[Any]
    owner_id: NotRequired[Any]
    poll_id: NotRequired[Any]
    published: NotRequired[Any]
    published_at: NotRequired[Any]
    published_showing_answer: NotRequired[Any]
    question_text: NotRequired[Any]
    quiz: NotRequired[Any]
    secret: NotRequired[Any]
    type: NotRequired[Any]

class PollOptionRow(TypedDict, total=False):
    option_desc: NotRequired[Any]
    option_id: NotRequired[Any]
    poll_id: NotRequired[Any]

class PollResponseRow(TypedDict, total=False):
    option_id: NotRequired[Any]
    option_desc: NotRequired[Any]
    correct_option: NotRequired[Any]
    option_responses_count: NotRequired[Any]
    poll_id: NotRequired[Any]
    poll_responses_count: NotRequired[Any]
    question_text: NotRequired[Any]
    type: NotRequired[Any]

class PollUserRow(TypedDict, total=False):
    option_desc_ids: NotRequired[Any]
    option_ids: NotRequired[Any]
    poll_id: NotRequired[Any]
    question_text: NotRequired[Any]
    responded: NotRequired[Any]
    type: NotRequired[Any]
    user_id: NotRequired[Any]

class BreakoutRoomRow(TypedDict, total=False):
    assigned_at: NotRequired[Any]
    breakout_room_meeting_id: NotRequired[Any]
    duration_in_seconds: NotRequired[Any]
    ended_at: NotRequired[Any]
    free_join: NotRequired[Any]
    has_joined: NotRequired[Any]
    invite_dismissed_at: NotRequired[Any]
    is_default_name: NotRequired[Any]
    is_last_assigned_room: NotRequired[Any]
    is_user_currently_in_room: NotRequired[Any]
    join_u_r_l: NotRequired[Any]
    name: NotRequired[Any]
    send_invitation_to_moderators: NotRequired[Any]
    sequence: NotRequired[Any]
    short_name: NotRequired[Any]
    show_invitation: NotRequired[Any]
    started_at: NotRequired[Any]

class TimerRow(TypedDict, total=False):
    accumulated: NotRequired[Any]
    active: NotRequired[Any]
    elapsed: NotRequired[Any]
    running: NotRequired[Any]
    song_track: NotRequired[Any]
    started_at: NotRequired[Any]
    stopwatch: NotRequired[Any]
    time: NotRequired[Any]

class PresPageCursorRow(TypedDict, total=False):
    is_current_page: NotRequired[Any]
    last_updated_at: NotRequired[Any]
    page_id: NotRequired[Any]
    presentation_id: NotRequired[Any]
    user_id: NotRequired[Any]
    x_percent: NotRequired[Any]
    y_percent: NotRequired[Any]
    meeting_id: NotRequired[Any]

class PresPresentationRow(TypedDict, total=False):
    created_at: NotRequired[Any]
    current: NotRequired[Any]
    download_file_extension: NotRequired[Any]
    download_file_uri: NotRequired[Any]
    downloadable: NotRequired[Any]
    export_to_chat_current_page: NotRequired[Any]
    export_to_chat_has_error: NotRequired[Any]
    export_to_chat_in_progress: NotRequired[Any]
    export_to_chat_status: NotRequired[Any]
    filename_converted: NotRequired[Any]
    is_default: NotRequired[Any]
    name: NotRequired[Any]
    presentation_id: NotRequired[Any]
    removable: NotRequired[Any]
    upload_completion_notified: NotRequired[Any]
    total_pages: NotRequired[Any]
    total_pages_uploaded: NotRequired[Any]
    upload_completed: NotRequired[Any]
    upload_error_details_json: NotRequired[Any]
    upload_error_msg_key: NotRequired[Any]
    upload_in_progress: NotRequired[Any]
    upload_temporary_id: NotRequired[Any]
    upload_user_id: NotRequired[Any]
    first_page_thumbnail_url: NotRequired[Any]

class CaptionActiveLocalesRow(TypedDict, total=False):
    caption_type: NotRequired[Any]
    locale: NotRequired[Any]

class MeetingUsersPoliciesRow(TypedDict, total=False):
    allow_mods_to_eject_cameras: NotRequired[Any]
    allow_mods_to_unmute_users: NotRequired[Any]
    allow_promote_guest_to_moderator: NotRequired[Any]
    authenticated_guest: NotRequired[Any]
    guest_lobby_message: NotRequired[Any]
    guest_policy: NotRequired[Any]
    max_user_concurrent_accesses: NotRequired[Any]
    max_users: NotRequired[Any]
    meeting_layout: NotRequired[Any]
    moderators_can_mute_audio: NotRequired[Any]
    moderators_can_unmute_audio: NotRequired[Any]
    user_camera_cap: NotRequired[Any]
    webcams_only_for_moderator: NotRequired[Any]
    multi_user_whiteboard_enabled: NotRequired[Any]
    require_user_consent_before_unmuting: NotRequired[Any]

class ChatRow(TypedDict, total=False):
    chat_id: NotRequired[Any]
    last_seen_at: NotRequired[Any]
    participant_id: NotRequired[Any]
    public: NotRequired[Any]
    total_messages: NotRequired[Any]
    total_unread: NotRequired[Any]
    visible: NotRequired[Any]
    pinned_message_id: NotRequired[Any]
    pinned_by_user_id: NotRequired[Any]
    pinned_at: NotRequired[Any]
    last_message: NotRequired[Any]
    last_message_at: NotRequired[Any]
    last_message_deleted_by_name: NotRequired[Any]

class PluginDataChannelEntryRow(TypedDict, total=False):
    channel_name: NotRequired[Any]
    created_at: NotRequired[Any]
    created_by: NotRequired[Any]
    entry_id: NotRequired[Any]
    payload_json: NotRequired[Any]
    plugin_name: NotRequired[Any]
    sub_channel_name: NotRequired[Any]
    to_roles: NotRequired[Any]

class PluginDataChannelEntryPublicRow(TypedDict, total=False):
    channel_name: NotRequired[Any]
    created_at: NotRequired[Any]
    created_by: NotRequired[Any]
    entry_id: NotRequired[Any]
    payload_json: NotRequired[Any]
    plugin_name: NotRequired[Any]
    sub_channel_name: NotRequired[Any]
    to_roles: NotRequired[Any]
    updated_at: NotRequired[Any]

class UserConnectionStatusRow(TypedDict, total=False):
    connection_alive_at: NotRequired[Any]
    meeting_id: NotRequired[Any]
    network_rtt_in_ms: NotRequired[Any]
    status: NotRequired[Any]
    status_updated_at: NotRequired[Any]
    user_id: NotRequired[Any]
    session_token: NotRequired[Any]
    client_session_u_u_i_d: NotRequired[Any]
    application_rtt_in_ms: NotRequired[Any]
    trace_log: NotRequired[Any]

class CurrentTimeRow(TypedDict, total=False):
    current_time_millis: NotRequired[Any]
    current_timestamp: NotRequired[Any]

class ExternalVideoRow(TypedDict, total=False):
    external_video_id: NotRequired[Any]
    external_video_url: NotRequired[Any]
    player_current_time: NotRequired[Any]
    player_playback_rate: NotRequired[Any]
    player_playing: NotRequired[Any]
    started_sharing_at: NotRequired[Any]
    stopped_sharing_at: NotRequired[Any]
    updated_at: NotRequired[Any]

class LayoutRow(TypedDict, total=False):
    camera_dock_aspect_ratio: NotRequired[Any]
    camera_dock_is_resizing: NotRequired[Any]
    camera_dock_placement: NotRequired[Any]
    camera_with_focus: NotRequired[Any]
    current_layout_type: NotRequired[Any]
    presentation_minimized: NotRequired[Any]
    propagate_layout: NotRequired[Any]
    updated_at: NotRequired[Any]
    screenshare_as_content: NotRequired[Any]
    set_by_user_id: NotRequired[Any]

class MeetingBreakoutPoliciesRow(TypedDict, total=False):
    breakout_rooms: NotRequired[Any]
    capture_notes: NotRequired[Any]
    capture_notes_filename: NotRequired[Any]
    capture_slides: NotRequired[Any]
    capture_slides_filename: NotRequired[Any]
    free_join: NotRequired[Any]
    parent_id: NotRequired[Any]
    private_chat_enabled: NotRequired[Any]
    record: NotRequired[Any]
    sequence: NotRequired[Any]
    parent_meeting_id: NotRequired[Any]

class MeetingGroupRow(TypedDict, total=False):
    group_id: NotRequired[Any]
    group_index: NotRequired[Any]
    name: NotRequired[Any]
    users_ext_id: NotRequired[Any]

class UserGuestRow(TypedDict, total=False):
    guest_lobby_message: NotRequired[Any]
    guest_status: NotRequired[Any]
    is_allowed: NotRequired[Any]
    is_denied: NotRequired[Any]
    is_waiting: NotRequired[Any]
    position_in_waiting_queue: NotRequired[Any]
    user_id: NotRequired[Any]

class MeetingRecordingRow(TypedDict, total=False):
    is_recording: NotRequired[Any]
    previous_recorded_time_in_seconds: NotRequired[Any]
    started_at: NotRequired[Any]
    started_by: NotRequired[Any]
    stopped_at: NotRequired[Any]
    stopped_by: NotRequired[Any]

class MeetingRecordingPoliciesRow(TypedDict, total=False):
    allow_start_stop_recording: NotRequired[Any]
    auto_start_recording: NotRequired[Any]
    keep_events: NotRequired[Any]
    record: NotRequired[Any]

class MeetingVoiceSettingsRow(TypedDict, total=False):
    dial_number: NotRequired[Any]
    mute_on_start: NotRequired[Any]
    tel_voice: NotRequired[Any]
    voice_conf: NotRequired[Any]

class UserTypingPrivateRow(TypedDict, total=False):
    chat_id: NotRequired[Any]
    last_typing_at: NotRequired[Any]
    started_typing_at: NotRequired[Any]
    user_id: NotRequired[Any]

class UserTypingPublicRow(TypedDict, total=False):
    chat_id: NotRequired[Any]
    last_typing_at: NotRequired[Any]
    started_typing_at: NotRequired[Any]
    user_id: NotRequired[Any]

class PresPageWritersRow(TypedDict, total=False):
    is_current_page: NotRequired[Any]
    page_id: NotRequired[Any]
    presentation_id: NotRequired[Any]
    user_id: NotRequired[Any]

class ScreenshareRow(TypedDict, total=False):
    content_type: NotRequired[Any]
    has_audio: NotRequired[Any]
    screenshare_conf: NotRequired[Any]
    screenshare_id: NotRequired[Any]
    started_at: NotRequired[Any]
    stopped_at: NotRequired[Any]
    stream: NotRequired[Any]
    vid_height: NotRequired[Any]
    vid_width: NotRequired[Any]
    voice_conf: NotRequired[Any]

class SharedNotesRow(TypedDict, total=False):
    last_updated_at: NotRequired[Any]
    model: NotRequired[Any]
    name: NotRequired[Any]
    pad_id: NotRequired[Any]
    pinned: NotRequired[Any]
    shared_notes_ext_id: NotRequired[Any]

class UserConnectionStatusHistoryRow(TypedDict, total=False):
    network_rtt_in_ms: NotRequired[Any]
    status: NotRequired[Any]
    status_updated_at: NotRequired[Any]
    user_id: NotRequired[Any]

class UserConnectionStatusReportRow(TypedDict, total=False):
    client_not_responding: NotRequired[Any]
    connection_alive_at: NotRequired[Any]
    current_status: NotRequired[Any]
    last_unstable_status: NotRequired[Any]
    last_unstable_status_at: NotRequired[Any]
    user_id: NotRequired[Any]
    meeting_id: NotRequired[Any]

class UserReactionRow(TypedDict, total=False):
    created_at: NotRequired[Any]
    expires_at: NotRequired[Any]
    reaction_emoji: NotRequired[Any]
    user_id: NotRequired[Any]

class UserWelcomeMsgsRow(TypedDict, total=False):
    welcome_msg: NotRequired[Any]
    welcome_msg_for_moderators: NotRequired[Any]

class MeetingClientSettingsRow(TypedDict, total=False):
    client_settings_json: NotRequired[Any]

class CaptionRow(TypedDict, total=False):
    caption_id: NotRequired[Any]
    caption_text: NotRequired[Any]
    caption_type: NotRequired[Any]
    created_at: NotRequired[Any]
    locale: NotRequired[Any]
    user_id: NotRequired[Any]

class MeetingLearningDashboardRow(TypedDict, total=False):
    learning_dashboard_access_token: NotRequired[Any]

class MeetingClientPluginSettingsRow(TypedDict, total=False):
    name: NotRequired[Any]
    settings: NotRequired[Any]

class PollUserCurrentRow(TypedDict, total=False):
    responded: NotRequired[Any]

class PresPresentationUploadTokenRow(TypedDict, total=False):
    presentation_id: NotRequired[Any]
    upload_temporary_id: NotRequired[Any]
    upload_token: NotRequired[Any]

class UserMetadataRow(TypedDict, total=False):
    parameter: NotRequired[Any]
    value: NotRequired[Any]

class UserVoiceActivityRow(TypedDict, total=False):
    end_time: NotRequired[Any]
    meeting_id: NotRequired[Any]
    muted: NotRequired[Any]
    start_time: NotRequired[Any]
    talking: NotRequired[Any]
    user_id: NotRequired[Any]
    voice_activity_at: NotRequired[Any]

class NotificationRow(TypedDict, total=False):
    created_at: NotRequired[Any]
    icon: NotRequired[Any]
    is_single_user_notification: NotRequired[Any]
    message_description: NotRequired[Any]
    message_id: NotRequired[Any]
    message_values: NotRequired[Any]
    notification_type: NotRequired[Any]
    role: NotRequired[Any]

class UserTranscriptionErrorRow(TypedDict, total=False):
    error_code: NotRequired[Any]
    error_message: NotRequired[Any]
    last_updated_at: NotRequired[Any]

class PluginRow(TypedDict, total=False):
    javascript_entrypoint_integrity: NotRequired[Any]
    javascript_entrypoint_url: NotRequired[Any]
    name: NotRequired[Any]
    logger_settings: NotRequired[Any]
    locales_base_url: NotRequired[Any]
    load_failure_reason: NotRequired[Any]
    load_failure_source: NotRequired[Any]

class UserPresenceLogRow(TypedDict, total=False):
    currently_in_meeting: NotRequired[Any]
    ext_id: NotRequired[Any]
    is_moderator: NotRequired[Any]
    user_id: NotRequired[Any]

class BreakoutRoomCreatedLatestRow(TypedDict, total=False):
    breakout_room_meeting_id: NotRequired[Any]
    capture_notes: NotRequired[Any]
    capture_slides: NotRequired[Any]
    created_at: NotRequired[Any]
    duration_in_seconds: NotRequired[Any]
    ended_at: NotRequired[Any]
    free_join: NotRequired[Any]
    is_default_name: NotRequired[Any]
    name: NotRequired[Any]
    send_invitation_to_moderators: NotRequired[Any]
    sequence: NotRequired[Any]
    short_name: NotRequired[Any]
    started_at: NotRequired[Any]

class UserLivekitRoomRow(TypedDict, total=False):
    room_name: NotRequired[Any]
    purpose: NotRequired[Any]
    token: NotRequired[Any]

class UserSessionRow(TypedDict, total=False):
    connections_alive: NotRequired[Any]
    enforce_layout: NotRequired[Any]
    session_name: NotRequired[Any]
    session_token: NotRequired[Any]

class UserSessionCurrentRow(TypedDict, total=False):
    enforce_layout: NotRequired[Any]
    session_name: NotRequired[Any]
    session_token: NotRequired[Any]

class BreakoutroomActivityRow(TypedDict, total=False):
    activity_name: NotRequired[Any]
    bucket_time: NotRequired[Any]
    total: NotRequired[Any]

class BreakoutRoomAssignedUserRow(TypedDict, total=False):
    user_id: NotRequired[Any]
    is_last_assigned_room: NotRequired[Any]
    assigned_at: NotRequired[Any]
    invite_dismissed_at: NotRequired[Any]
    is_last_joined_room: NotRequired[Any]
    has_joined: NotRequired[Any]
    joined_at: NotRequired[Any]
    is_user_currently_in_room: NotRequired[Any]

class BreakoutRoomCommonPropertiesRow(TypedDict, total=False):
    capture_notes: NotRequired[Any]
    capture_slides: NotRequired[Any]
    duration_in_seconds: NotRequired[Any]
    free_join: NotRequired[Any]
    send_invitation_to_moderators: NotRequired[Any]
    started_at: NotRequired[Any]

class BreakoutRoomLastJoinedRoomRow(TypedDict, total=False):
    breakout_room_meeting_id: NotRequired[Any]
    is_default_name: NotRequired[Any]
    is_user_currently_in_room: NotRequired[Any]
    sequence: NotRequired[Any]
    short_name: NotRequired[Any]
    user_id: NotRequired[Any]

class BreakoutRoomParticipantRow(TypedDict, total=False):
    is_audio_only: NotRequired[Any]
    user_id: NotRequired[Any]

class BreakoutRoomUserActivityRow(TypedDict, total=False):
    activity_name: NotRequired[Any]
    breakout_room_meeting_id: NotRequired[Any]
    bucket_time: NotRequired[Any]
    count: NotRequired[Any]

class BreakoutRoomUserSummaryRow(TypedDict, total=False):
    total_of_breakout_rooms: NotRequired[Any]
    total_of_is_user_currently_in_room: NotRequired[Any]
    total_of_show_invitation: NotRequired[Any]
    total_of_join_u_r_l: NotRequired[Any]

class CaptionHistoryRow(TypedDict, total=False):
    created_at: NotRequired[Any]
    caption_text: NotRequired[Any]
    caption_id: NotRequired[Any]
    user_id: NotRequired[Any]
    caption_type: NotRequired[Any]
    locale: NotRequired[Any]

class ChatMessageReactionRow(TypedDict, total=False):
    created_at: NotRequired[Any]
    reaction_emoji: NotRequired[Any]
    user_id: NotRequired[Any]

class MediaGroupRow(TypedDict, total=False):
    group_id: NotRequired[Any]
    media_type: NotRequired[Any]
    locked: NotRequired[Any]
    record: NotRequired[Any]
    created_by: NotRequired[Any]

class PluginDataChannelEntryPrivateRow(TypedDict, total=False):
    created_at: NotRequired[Any]
    plugin_name: NotRequired[Any]
    sub_channel_name: NotRequired[Any]
    channel_name: NotRequired[Any]
    entry_id: NotRequired[Any]
    payload_json: NotRequired[Any]
    created_by: NotRequired[Any]
    updated_at: NotRequired[Any]
    to_roles: NotRequired[Any]

class UserBreakoutRoomLastAssignedRoomRow(TypedDict, total=False):
    breakout_room_meeting_id: NotRequired[Any]
    is_default_name: NotRequired[Any]
    is_user_currently_in_room: NotRequired[Any]
    sequence: NotRequired[Any]
    short_name: NotRequired[Any]
    user_id: NotRequired[Any]

class UserBreakoutRoomLastJoinedRoomRow(TypedDict, total=False):
    breakout_room_meeting_id: NotRequired[Any]
    is_default_name: NotRequired[Any]
    is_user_currently_in_room: NotRequired[Any]
    sequence: NotRequired[Any]
    short_name: NotRequired[Any]
    user_id: NotRequired[Any]

class UserCurrentBreakoutRoomLastAssignedRoomRow(TypedDict, total=False):
    breakout_room_meeting_id: NotRequired[Any]
    is_default_name: NotRequired[Any]
    is_user_currently_in_room: NotRequired[Any]
    sequence: NotRequired[Any]
    short_name: NotRequired[Any]
    user_id: NotRequired[Any]

class UserCurrentBreakoutRoomLastJoinedRoomRow(TypedDict, total=False):
    breakout_room_meeting_id: NotRequired[Any]
    is_default_name: NotRequired[Any]
    is_user_currently_in_room: NotRequired[Any]
    sequence: NotRequired[Any]
    short_name: NotRequired[Any]
    user_id: NotRequired[Any]

class UserCurrentCameraRow(TypedDict, total=False):
    content_type: NotRequired[Any]
    has_audio: NotRequired[Any]
    show_as_content: NotRequired[Any]
    stream_id: NotRequired[Any]
    user_id: NotRequired[Any]

class UserLockSettingsRow(TypedDict, total=False):
    disable_public_chat: NotRequired[Any]

class UserMediaGroupRow(TypedDict, total=False):
    group_id: NotRequired[Any]
    user_id: NotRequired[Any]
    sender: NotRequired[Any]
    receiver: NotRequired[Any]
    active: NotRequired[Any]
    media_type: NotRequired[Any]
    created_at: NotRequired[Any]

class UserRefRow(TypedDict, total=False):
    authed: NotRequired[Any]
    avatar: NotRequired[Any]
    away: NotRequired[Any]
    banned: NotRequired[Any]
    caption_locale: NotRequired[Any]
    client_type: NotRequired[Any]
    color: NotRequired[Any]
    disconnected: NotRequired[Any]
    expired: NotRequired[Any]
    ext_id: NotRequired[Any]
    guest: NotRequired[Any]
    guest_status: NotRequired[Any]
    whiteboard_write_access: NotRequired[Any]
    is_dial_in: NotRequired[Any]
    is_moderator: NotRequired[Any]
    currently_in_meeting: NotRequired[Any]
    joined: NotRequired[Any]
    locked: NotRequired[Any]
    logged_out: NotRequired[Any]
    mobile: NotRequired[Any]
    name: NotRequired[Any]
    name_sortable: NotRequired[Any]
    first_name: NotRequired[Any]
    first_name_sortable: NotRequired[Any]
    last_name: NotRequired[Any]
    last_name_sortable: NotRequired[Any]
    pinned: NotRequired[Any]
    pinned_time: NotRequired[Any]
    presenter: NotRequired[Any]
    raise_hand: NotRequired[Any]
    reaction_emoji: NotRequired[Any]
    registered_on: NotRequired[Any]
    role: NotRequired[Any]
    speech_locale: NotRequired[Any]
    user_id: NotRequired[Any]

class UserWhiteboardCursorAccessRow(TypedDict, total=False):
    is_moderator: NotRequired[Any]
    meeting_id: NotRequired[Any]
    name: NotRequired[Any]
    presenter: NotRequired[Any]
    user_id: NotRequired[Any]

class UserWhiteboardWriteAccessRow(TypedDict, total=False):
    is_moderator: NotRequired[Any]
    name: NotRequired[Any]
    presenter: NotRequired[Any]
    user_id: NotRequired[Any]

TABLE_MODELS = {
    'meeting': MeetingRow,
    'user_current': UserCurrentRow,
    'chat_message_private': ChatMessagePrivateRow,
    'chat_message_public': ChatMessagePublicRow,
    'user': UserRow,
    'pres_annotation_curr': PresAnnotationCurrRow,
    'pres_annotation_history_curr': PresAnnotationHistoryCurrRow,
    'user_camera': UserCameraRow,
    'breakoutRoom_user': BreakoutRoomUserRow,
    'chat_user': ChatUserRow,
    'meeting_componentFlags': MeetingComponentFlagsRow,
    'pres_page': PresPageRow,
    'pres_page_curr': PresPageCurrRow,
    'user_clientSettings': UserClientSettingsRow,
    'user_voice': UserVoiceRow,
    'meeting_lockSettings': MeetingLockSettingsRow,
    'poll': PollRow,
    'poll_option': PollOptionRow,
    'poll_response': PollResponseRow,
    'poll_user': PollUserRow,
    'breakoutRoom': BreakoutRoomRow,
    'timer': TimerRow,
    'pres_page_cursor': PresPageCursorRow,
    'pres_presentation': PresPresentationRow,
    'caption_activeLocales': CaptionActiveLocalesRow,
    'meeting_usersPolicies': MeetingUsersPoliciesRow,
    'chat': ChatRow,
    'pluginDataChannelEntry': PluginDataChannelEntryRow,
    'pluginDataChannelEntry_public': PluginDataChannelEntryPublicRow,
    'user_connectionStatus': UserConnectionStatusRow,
    'current_time': CurrentTimeRow,
    'externalVideo': ExternalVideoRow,
    'layout': LayoutRow,
    'meeting_breakoutPolicies': MeetingBreakoutPoliciesRow,
    'meeting_group': MeetingGroupRow,
    'user_guest': UserGuestRow,
    'meeting_recording': MeetingRecordingRow,
    'meeting_recordingPolicies': MeetingRecordingPoliciesRow,
    'meeting_voiceSettings': MeetingVoiceSettingsRow,
    'user_typing_private': UserTypingPrivateRow,
    'user_typing_public': UserTypingPublicRow,
    'pres_page_writers': PresPageWritersRow,
    'screenshare': ScreenshareRow,
    'sharedNotes': SharedNotesRow,
    'user_connectionStatusHistory': UserConnectionStatusHistoryRow,
    'user_connectionStatusReport': UserConnectionStatusReportRow,
    'user_reaction': UserReactionRow,
    'user_welcomeMsgs': UserWelcomeMsgsRow,
    'meeting_clientSettings': MeetingClientSettingsRow,
    'caption': CaptionRow,
    'meeting_learningDashboard': MeetingLearningDashboardRow,
    'meeting_clientPluginSettings': MeetingClientPluginSettingsRow,
    'pollUserCurrent': PollUserCurrentRow,
    'pres_presentation_uploadToken': PresPresentationUploadTokenRow,
    'user_metadata': UserMetadataRow,
    'user_voice_activity': UserVoiceActivityRow,
    'notification': NotificationRow,
    'user_transcriptionError': UserTranscriptionErrorRow,
    'plugin': PluginRow,
    'user_presenceLog': UserPresenceLogRow,
    'breakoutRoom_createdLatest': BreakoutRoomCreatedLatestRow,
    'user_livekit_room': UserLivekitRoomRow,
    'user_session': UserSessionRow,
    'user_session_current': UserSessionCurrentRow,
    'breakoutroom_activity': BreakoutroomActivityRow,
    'breakoutRoom_assignedUser': BreakoutRoomAssignedUserRow,
    'breakoutRoom_commonProperties': BreakoutRoomCommonPropertiesRow,
    'breakoutRoom_lastJoinedRoom': BreakoutRoomLastJoinedRoomRow,
    'breakoutRoom_participant': BreakoutRoomParticipantRow,
    'breakoutRoom_user_activity': BreakoutRoomUserActivityRow,
    'breakoutRoom_user_summary': BreakoutRoomUserSummaryRow,
    'caption_history': CaptionHistoryRow,
    'chat_message_reaction': ChatMessageReactionRow,
    'mediaGroup': MediaGroupRow,
    'pluginDataChannelEntry_private': PluginDataChannelEntryPrivateRow,
    'user_breakoutRoom_lastAssignedRoom': UserBreakoutRoomLastAssignedRoomRow,
    'user_breakoutRoom_lastJoinedRoom': UserBreakoutRoomLastJoinedRoomRow,
    'user_current_breakoutRoom_lastAssignedRoom': UserCurrentBreakoutRoomLastAssignedRoomRow,
    'user_current_breakoutRoom_lastJoinedRoom': UserCurrentBreakoutRoomLastJoinedRoomRow,
    'user_current_camera': UserCurrentCameraRow,
    'user_lockSettings': UserLockSettingsRow,
    'user_mediaGroup': UserMediaGroupRow,
    'user_ref': UserRefRow,
    'user_whiteboardCursorAccess': UserWhiteboardCursorAccessRow,
    'user_whiteboardWriteAccess': UserWhiteboardWriteAccessRow,
}
