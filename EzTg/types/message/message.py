from ..base import TelegramObject, parse, parse_list
from ..chat.chat import Chat
from ..inlinekeyboard import InlineKeyboard
from ..location import Location
from ..user.user import User
from .animation import Animation
from .audio import Audio
from .chat_boost_added import ChatBoostAdded
from .chat_shared import ChatShared
from .contact import Contact
from .dice import Dice
from .document import Document
from .external_reply_info import ExternalReplyInfo
from .forum_topic import (ForumTopicClosed, ForumTopicCreated,
                          ForumTopicEdited, ForumTopicReopened,
                          GeneralForumTopicHidden, GeneralForumTopicUnhidden)
from .game import Game
from .giveaway import (Giveaway, GiveawayCompleted, GiveawayCreated,
                       GiveawayWinners)
from .invoice import Invoice
from .link_preview_options import LinkPreviewOptions
from .maybe_inaccessible_message import MaybeInaccessibleMessage
from .message_auto_delete_timer_changed import MessageAutoDeleteTimerChanged
from .message_origin import MessageOrigin
from .messageentity import MessageEntity
from .passport_data import PassportData
from .photosize import PhotoSize
from .poll import Poll
from .proximity_alert_triggered import ProximityAlertTriggered
from .refunded_payment import RefundedPayment
from .sticker import Sticker
from .story import Story
from .successful_payment import SuccessfulPayment
from .text_quote import TextQuote
from .users_shared import UsersShared
from .venue import Venue
from .video import Video
from .video_chat import (VideoChatEnded, VideoChatParticipantsInvited,
                         VideoChatScheduled, VideoChatStarted)
from .videonote import VideoNote
from .voice import Voice
from .web_app_data import WebAppData
from .write_access_allowed import WriteAccessAllowed


class Message(TelegramObject):
    """Represents a message.

    Attributes
    ----------
    message_id: `int`
        Unique message identifier inside this chat.
    message_thread_id: `int`
        Optional. Unique identifier of a message thread to which the message belongs; for supergroups only
    from: `User`
        Optional. Sender, empty for messages sent to channels.
    sender_chat: `Chat`
        Optional. Sender of the message, sent on behalf of a chat. The channel itself for channel messages. The supergroup itself for messages from anonymous group administrators. The linked channel for messages automatically forwarded to the discussion group.
    date: `int`
        Date the message was sent in Unix time.
    chat: `Chat`
        Conversation the message belongs to.
    forward_origin: `MessageOrigin`
        Optional. For forwarded messages, sender of the original message.
    is_topic_message: `bool`
        Optional. True, if message is sent to a forum topic.
    is_automatic_forward: `bool`
        Optional. True, if the message is a channel post that was automatically forwarded to the connected discussion group.
    reply_to_message: `Message`
        Optional. For replies, the original message. Note that the Message object in this field will not contain further reply_to_message fields even if it itself is a reply.
    external_reply: `ExternalReplyInfo`
        Optional. Information about the message that is being replied to, which may come from another chat or forum topic.
    quote: `TextQuote`
        Optional. For replies that quote part of the original message, the quoted part of the message
    edit_date: `int`
        Optional. Date the message was last edited in Unix time
    media_group_id: `str`
        Optional. The unique identifier of a media message group this message belongs to.
    author_signature: `str`
        Optional. Signature of the post author for messages in channels, or the custom title of an anonymous group administrator.
    text: `str`
        Optional. For text messages, the actual UTF-8 text of the message.
    entities: `Array of MessageEntity`
        Optional. For text messages, special entities like usernames, URLs, bot commands, etc. that appear in the text
    link_preview_options: `LinkPreviewOptions`
        Optional. Options used for link preview generation for the message, if it is a text message and link preview options were changed.
    animation: `Animation`
        Optional. Message is an animation, information about the animation. For backward compatibility, when this field is set, the document field will also be set.
    audio: `Audio`
        Optional. Message is an audio file, information about the file.
    document: `Document`
        Optional. Message is a general file, information about the file.
    photo: `Array of PhotoSize`
        Optional. Message is a photo, available sizes of the photo.
    sticker: `Sticker`
        Optional. Message is a sticker, information about the sticker.
    story: `Story`
        Optional. Message is a forwarded story.
    video: `Video`
        Optional. Message is a video, information about the video.
    video_note: `VideoNote`
        Optional. Message is a video note, information about the video message.
    voice: `Voice`
        Optional. Message is a voice message, information about the file.
    caption: `str`
        Optional. Caption for the animation, audio, document, photo, video or voice
    caption_entities: `Array of MessageEntity`
        Optional. For messages with a caption, special entities like usernames, URLs, bot commands, etc. that appear in the caption.
    has_media_spoiler: `bool`
        Optional. True, if the message media is covered by a spoiler animation.
    contact: `Contact`
        Optional. Message is a shared contact, information about the contact.
    dice: `Dice`
        Optional. Message is a dice with random value.
    game: `Game`
        Optional. Message is a game, information about the game.
    poll: `Poll`
        Optional. Message is a native poll, information about the poll.
    venue: `Venue`
        Optional. Message is a venue, information about the venue. For backward compatibility, when this field is set, the location field will also be set
    location: `Location`
        Optional. Message is a shared location, information about the location.
    new_chat_members: `Array of User`
        Optional. New members that were added to the group or supergroup and information about them (the bot itself may be one of these members).
    left_chat_member: `User`
        Optional. A member was removed from the group, information about them (this member may be the bot itself).
    new_chat_title: `str`
        Optional. A chat title was changed to this value.
    new_chat_photo: `Array of PhotoSize`
        Optional. A chat photo was change to this value.
    delete_chat_photo: `bool`
        Optional. Service message: the chat photo was deleted.
    group_chat_created: `bool`
        Optional. Service message: the group has been created.
    supergroup_chat_created: `bool`
        Optional. Service message: the supergroup has been created. This field can't be received in a message coming through updates, because bot can't be a member of a supergroup when it is created. It can only be found in reply_to_message if someone replies to a very first message in a directly created supergroup.
    channel_chat_created: `bool`
        Optional. Service message: the channel has been created. This field can't be received in a message coming through updates, because bot can't be a member of a channel when it is created. It can only be found in reply_to_message if someone replies to a very first message in a channel.
    message_auto_delete_timer_changed: `MessageAutoDeleteTimerChanged`
        Optional. Service message: auto-delete timer settings changed in the chat.
    migrate_to_chat_id: `int`
        Optional. The group has been migrated to a supergroup with the specified identifier. This number may have more than 32 significant bits and some programming languages may have difficulty/silent defects in interpreting it. But it has at most 52 significant bits, so a signed 64-bit integer or double-precision float type are safe for storing this identifier.
    migrate_from_chat_id: `int`
        Optional. The supergroup has been migrated from a group with the specified identifier. This number may have more than 32 significant bits and some programming languages may have difficulty/silent defects in interpreting it. But it has at most 52 significant bits, so a signed 64-bit integer or double-precision float type are safe for storing this identifier.
    pinned_message: `MaybeInaccessibleMessage`
        Optional. Specified message was pinned. Note that the Message object in this field will not contain further reply_to_message fields even if it itself is a reply.
    invoice: `Invoice`
        Optional. Message is an invoice for a payment, information about the invoice. For backward compatibility, when this field is set, the document field will also be set.
    successful_payment: `SuccessfulPayment`
        Optional. Message is a service message about a successful payment, information about the payment. For backward compatibility, when this field is set, the invoice field will also be set.
    users_shared: `UsersShared`
        Optional. Service message: users were shared with the bot.
    chat_shared: `ChatShared`
        Optional. Service message: a chat was shared with the bot.
    connected_website: `str`
        Optional. The domain name of the website on which the user has logged in.
    write_access_allowed: `WriteAccessAllowed`
        Optional. Service message: the user allowed the bot to write messages after adding it to the attachment or side menu, launching a Web App from a link, or accepting an explicit request from a Web App sent by the method requestWriteAccess
    passport_data: `PassportData`
        Optional. Telegram Passport data
    proximity_alert_triggered: `ProximityAlertTriggered`
        Optional. Service message. A user in the chat triggered another user's proximity alert while sharing Live Location.
    forum_topic_created: `ForumTopicCreated`
        Optional. Service message: forum topic created.
    forum_topic_edited: `ForumTopicEdited`
        Optional. Service message: forum topic edited.
    forum_topic_closed: `ForumTopicClosed`
        Optional. Service message: forum topic closed.
    forum_topic_reopened: `ForumTopicReopened`
        Optional. Service message: forum topic reopened.
    general_forum_topic_hidden: `GeneralForumTopicHidden`
        Optional. Service message: the 'General' forum topic hidden.
    general_forum_topic_unhidden: `GeneralForumTopicUnhidden`
        Optional. Service message: the 'General' forum topic unhidden.
    giveaway_created: `GiveawayCreated`
        Optional. Service message: a scheduled giveaway was created.
    giveaway: `Giveaway`
        Optional. The message is a scheduled giveaway message.
    giveaway_winners: `GiveawayWinners`
        Optional. A giveaway with public winners was completed.
    giveaway_completed: `GiveawayCompleted`
        Optional. Service message: a giveaway without public winners was completed.
    video_chat_scheduled: `VideoChatScheduled`
        Optional. Service message: video chat scheduled.
    video_chat_started: `VideoChatStarted`
        Optional. Service message: video chat started.
    video_chat_ended: `VideoChatEnded`
        Optional. Service message: video chat ended.
    video_chat_participants_invited: `VideoChatParticipantsInvited`
        Optional. Service message: new participants invited to a video chat.
    web_app_data: `WebAppData`
        Optional. Service message: data sent by a Web App.
    has_protected_content: `bool`
        Optional. True, if the message can't be forwarded.
    is_from_offline: `bool`
        Optional. True, if the message was sent by an implicit action, for example, as an away or a greeting business message, or as a scheduled message.
    business_connection_id: `str`
        Optional. Unique identifier of the business connection from which the message was received.
    sender_business_bot: `User`
        Optional. The bot that actually sent the message on behalf of the business account.
    sender_boost_count: `int`
        Optional. If the sender of the message boosted the chat, the number of boosts added by the user.
    via_bot: `User`
        Optional. Bot through which the message was sent.
    reply_to_story: `Story`
        Optional. For replies to a story, the original story.
    show_caption_above_media: `bool`
        Optional. True, if the caption must be shown above the message media.
    effect_id: `str`
        Optional. Unique identifier of the message effect added to the message.
    refunded_payment: `RefundedPayment`
        Optional. Message is a service message about a refunded payment, information about the payment.
    boost_added: `ChatBoostAdded`
        Optional. Service message: user boosted the chat.
    *others*
        Newer Bot API fields that have no dedicated class yet (`paid_media`, `checklist`, `gift`, `unique_gift`, `chat_background_set`, `suggested_post_*`, `direct_message_price_changed`, ...) are exposed as the raw `dict` Telegram sent, and are `None` when absent. See `Message._RAW_FIELDS`.
    reply_markup: `InlineKeyboard`
        Optional. Inline keyboard attached to the message. login_url buttons are represented as ordinary url buttons.
    """

    # JSON key -> class, for fields holding a single object.
    _OBJECT_FIELDS = {
        "from": User,
        "sender_chat": Chat,
        "sender_business_bot": User,
        "forward_origin": MessageOrigin,
        "external_reply": ExternalReplyInfo,
        "quote": TextQuote,
        "reply_to_story": Story,
        "via_bot": User,
        "link_preview_options": LinkPreviewOptions,
        "animation": Animation,
        "audio": Audio,
        "document": Document,
        "sticker": Sticker,
        "story": Story,
        "video": Video,
        "video_note": VideoNote,
        "voice": Voice,
        "contact": Contact,
        "dice": Dice,
        "game": Game,
        "poll": Poll,
        "venue": Venue,
        "location": Location,
        "left_chat_member": User,
        "message_auto_delete_timer_changed": MessageAutoDeleteTimerChanged,
        "pinned_message": MaybeInaccessibleMessage,
        "invoice": Invoice,
        "successful_payment": SuccessfulPayment,
        "refunded_payment": RefundedPayment,
        "users_shared": UsersShared,
        "chat_shared": ChatShared,
        "write_access_allowed": WriteAccessAllowed,
        "passport_data": PassportData,
        "proximity_alert_triggered": ProximityAlertTriggered,
        "boost_added": ChatBoostAdded,
        "forum_topic_created": ForumTopicCreated,
        "forum_topic_edited": ForumTopicEdited,
        "forum_topic_closed": ForumTopicClosed,
        "forum_topic_reopened": ForumTopicReopened,
        "general_forum_topic_hidden": GeneralForumTopicHidden,
        "general_forum_topic_unhidden": GeneralForumTopicUnhidden,
        "giveaway_created": GiveawayCreated,
        "giveaway": Giveaway,
        "giveaway_winners": GiveawayWinners,
        "giveaway_completed": GiveawayCompleted,
        "video_chat_scheduled": VideoChatScheduled,
        "video_chat_started": VideoChatStarted,
        "video_chat_ended": VideoChatEnded,
        "video_chat_participants_invited": VideoChatParticipantsInvited,
        "web_app_data": WebAppData,
        "reply_markup": InlineKeyboard,
    }

    # JSON key -> class, for fields holding a list of objects.
    _LIST_FIELDS = {
        "entities": MessageEntity,
        "photo": PhotoSize,
        "caption_entities": MessageEntity,
        "new_chat_members": User,
        "new_chat_photo": PhotoSize,
    }

    # Fields copied as they are (str / int / bool).
    _PLAIN_FIELDS = (
        "message_thread_id", "sender_boost_count", "sender_tag", "date",
        "business_connection_id", "is_topic_message", "is_automatic_forward",
        "edit_date", "has_protected_content", "is_from_offline",
        "is_paid_post", "media_group_id", "author_signature",
        "paid_star_count", "text", "effect_id", "caption",
        "show_caption_above_media", "has_media_spoiler", "new_chat_title",
        "delete_chat_photo", "group_chat_created", "supergroup_chat_created",
        "channel_chat_created", "migrate_to_chat_id", "migrate_from_chat_id",
        "connected_website",
    )

    # Newer Bot API fields with no dedicated class yet: kept as raw dicts.
    _RAW_FIELDS = (
        "direct_messages_topic", "receiver_user", "suggested_post_info",
        "rich_message", "live_photo", "paid_media", "widget", "checklist",
        "chat_owner_left", "chat_owner_changed", "gift", "unique_gift",
        "gift_upgrade_sent", "chat_background_set", "checklist_tasks_done",
        "checklist_tasks_added", "direct_message_price_changed",
        "paid_message_price_changed", "paid_messages_waived",
        "suggested_post_approved", "suggested_post_approval_failed",
        "suggested_post_declined", "suggested_post_paid",
        "suggested_post_refunded",
    )

    def __init__(self, data):
        self.message_id = data["message_id"]
        self.chat = Chat(data["chat"])
        for key in self._PLAIN_FIELDS + self._RAW_FIELDS:
            setattr(self, key, data.get(key))
        for key, cls in self._OBJECT_FIELDS.items():
            # `from` is a Python keyword, so it is exposed as `from_`.
            setattr(self, "from_" if key == "from" else key,
                    parse(data, key, cls))
        for key, cls in self._LIST_FIELDS.items():
            setattr(self, key, parse_list(data, key, cls))
        self.reply_to_message = parse(data, "reply_to_message", Message)

    @property
    def is_service_message(self):
        """True if this message is a service message (members joined, pinned message, ...)."""
        return any(
            getattr(self, key) is not None for key in (
                "new_chat_members", "left_chat_member", "new_chat_title",
                "new_chat_photo", "delete_chat_photo", "group_chat_created",
                "supergroup_chat_created", "channel_chat_created",
                "message_auto_delete_timer_changed", "migrate_to_chat_id",
                "migrate_from_chat_id", "pinned_message", "forum_topic_created",
                "forum_topic_edited", "forum_topic_closed",
                "forum_topic_reopened", "video_chat_started",
                "video_chat_ended", "video_chat_scheduled",
                "video_chat_participants_invited"))
