from ..base import TelegramObject, parse, parse_list
from .location import ChatLocation
from .permissions import ChatPermissions
from .photo import ChatPhoto


class Chat(TelegramObject):
    """Represents a telegram chat, as embedded in other objects (e.g. `Message.chat`).

    Use `ChatFullInfo` (returned by `TelegramClient.get_entity`) for the extended information.

    Attributes
    ----------
    id: `int`
        Unique identifier for this chat.
    type: `str`
        Type of chat, can be either `private`, `group`, `supergroup` or `channel`.
    title: `str`
        Optional. Title, for supergroups, channels and group chats.
    username: `str`
        Optional. Username, for private chats, supergroups and channels if available.
    first_name: `str`
        Optional. First name of the other party in a private chat.
    last_name: `str`
        Optional. Last name of the other party in a private chat.
    is_forum: `bool`
        Optional. True, if the supergroup chat is a forum (has topics enabled).
    is_direct_messages: `bool`
        Optional. True, if the chat is the direct messages chat of a channel.
    photo: `ChatPhoto`
        Optional. Chat photo. Returned only in getChat.
    active_usernames: `list of str`
        Optional. Active usernames. Returned only in getChat.
    emoji_status_custom_emoji_id: `str`
        Optional. Emoji status custom emoji id. Returned only in getChat.
    bio: `str`
        Optional. Bio of the other party in a private chat. Returned only in getChat.
    has_private_forwards: `bool`
        Optional. Returned only in getChat.
    has_restricted_voice_and_video_messages: `bool`
        Optional. Returned only in getChat.
    join_to_send_messages: `bool`
        Optional. Returned only in getChat.
    join_by_request: `bool`
        Optional. Returned only in getChat.
    description: `str`
        Optional. Description. Returned only in getChat.
    invite_link: `str`
        Optional. Primary invite link. Returned only in getChat.
    pinned_message: `Message`
        Optional. Most recent pinned message; set by `ChatFullInfo`, `None` on a plain `Chat`.
    permissions: `ChatPermissions`
        Optional. Default member permissions. Returned only in getChat.
    slow_mode_delay: `int`
        Optional. Returned only in getChat.
    message_auto_delete_time: `int`
        Optional. Returned only in getChat.
    has_aggressive_anti_spam_enabled: `bool`
        Optional. Returned only in getChat.
    has_hidden_members: `bool`
        Optional. Returned only in getChat.
    has_protected_content: `bool`
        Optional. Returned only in getChat.
    sticker_set_name: `str`
        Optional. Returned only in getChat.
    can_set_sticker_set: `bool`
        Optional. Returned only in getChat.
    linked_chat_id: `int`
        Optional. Returned only in getChat.
    location: `ChatLocation`
        Optional. Returned only in getChat.
    """

    def __init__(self, data: dict):
        self.id = data["id"]
        self.type = data["type"]
        self.title = data.get("title")
        self.username = data.get("username")
        self.first_name = data.get("first_name")
        self.last_name = data.get("last_name")
        self.is_forum = data.get("is_forum")
        self.is_direct_messages = data.get("is_direct_messages")
        # Only returned by getChat, always None on a plain `Chat`.
        # Defined here so that attribute access never fails on either class.
        self.photo = parse(data, "photo", ChatPhoto)
        self.active_usernames = data.get("active_usernames")
        self.emoji_status_custom_emoji_id = data.get(
            "emoji_status_custom_emoji_id")
        self.bio = data.get("bio")
        self.has_private_forwards = data.get("has_private_forwards")
        self.has_restricted_voice_and_video_messages = data.get(
            "has_restricted_voice_and_video_messages")
        self.join_to_send_messages = data.get("join_to_send_messages")
        self.join_by_request = data.get("join_by_request")
        self.description = data.get("description")
        self.invite_link = data.get("invite_link")
        self.pinned_message = None
        self.permissions = parse(data, "permissions", ChatPermissions)
        self.slow_mode_delay = data.get("slow_mode_delay")
        self.message_auto_delete_time = data.get("message_auto_delete_time")
        self.has_aggressive_anti_spam_enabled = data.get(
            "has_aggressive_anti_spam_enabled")
        self.has_hidden_members = data.get("has_hidden_members")
        self.has_protected_content = data.get("has_protected_content")
        self.sticker_set_name = data.get("sticker_set_name")
        self.can_set_sticker_set = data.get("can_set_sticker_set")
        self.linked_chat_id = data.get("linked_chat_id")
        self.location = parse(data, "location", ChatLocation)

    @property
    def full_name(self):
        """Title for groups/channels, ``first_name last_name`` for private chats."""
        if self.title:
            return self.title
        return " ".join(n for n in (self.first_name, self.last_name) if n)

    @property
    def pinned_message_id(self):
        """Id of the pinned message (``None`` when there is none or it is unknown)."""
        return self.pinned_message.message_id if self.pinned_message else None


class ChatFullInfo(Chat):
    """Full information about a chat, returned by `getChat`. Inherits every `Chat` attribute.

    Attributes
    ----------
    accent_color_id: `int`
        Identifier of the accent color for the chat name and backgrounds of the chat photo, reply header, and link preview.
    max_reaction_count: `int`
        The maximum number of reactions that can be set on a message in the chat.
    photo: `ChatPhoto`
        Optional. Chat photo.
    active_usernames: `list of str`
        Optional. If non-empty, the list of all active chat usernames; for private chats, supergroups and channels.
    birthdate: `dict`
        Optional. Birthdate of the other party in a private chat. Raw dict.
    business_intro: `dict`
        Optional. Business intro for private chats. Raw dict.
    business_location: `dict`
        Optional. Business location for private chats. Raw dict.
    business_opening_hours: `dict`
        Optional. Business opening hours for private chats. Raw dict.
    personal_chat: `Chat`
        Optional. For private chats, the personal channel of the user.
    parent_chat: `Chat`
        Optional. Information about the corresponding channel chat; for direct messages chats only.
    available_reactions: `list of dict`
        Optional. List of available reactions allowed in the chat. If omitted, then all emoji reactions are allowed.
    background_custom_emoji_id: `str`
        Optional. Custom emoji identifier of the emoji chosen by the chat for the reply header and link preview background.
    profile_accent_color_id: `int`
        Optional. Identifier of the accent color for the chat's profile background.
    profile_background_custom_emoji_id: `str`
        Optional. Custom emoji identifier of the emoji chosen by the chat for its profile background.
    emoji_status_custom_emoji_id: `str`
        Optional. Custom emoji identifier of the emoji status of the chat or the other party in a private chat.
    emoji_status_expiration_date: `int`
        Optional. Expiration date of the emoji status of the chat or the other party in a private chat, in Unix time, if any.
    bio: `str`
        Optional. Bio of the other party in a private chat.
    has_private_forwards: `bool`
        Optional. True, if privacy settings of the other party in the private chat allows to use tg://user?id=<user_id> links only in chats with the user.
    has_restricted_voice_and_video_messages: `bool`
        Optional. True, if the privacy settings of the other party restrict sending voice and video note messages in the private chat.
    join_to_send_messages: `bool`
        Optional. True, if users need to join the supergroup before they can send messages.
    join_by_request: `bool`
        Optional. True, if all users directly joining the supergroup without using an invite link need to be approved by supergroup administrators.
    description: `str`
        Optional. Description, for groups, supergroups and channel chats.
    invite_link: `str`
        Optional. Primary invite link, for groups, supergroups and channel chats.
    pinned_message: `Message`
        Optional. The most recent pinned message (by sending date).
    permissions: `ChatPermissions`
        Optional. Default chat member permissions, for groups and supergroups.
    accepted_gift_types: `dict`
        Information about types of gifts that are accepted by the chat or by the corresponding user for private chats. Kept as a raw dict.
    can_send_paid_media: `bool`
        Optional. True, if paid media messages can be sent or forwarded to the channel chat.
    slow_mode_delay: `int`
        Optional. For supergroups, the minimum allowed delay between consecutive messages sent by each unprivileged user; in seconds.
    unrestrict_boost_count: `int`
        Optional. For supergroups, the minimum number of boosts that a non-administrator user needs to add in order to ignore slow mode and chat permissions.
    message_auto_delete_time: `int`
        Optional. The time after which all messages sent to the chat will be automatically deleted; in seconds.
    has_aggressive_anti_spam_enabled: `bool`
        Optional. True, if aggressive anti-spam checks are enabled in the supergroup. Only available to chat administrators.
    has_hidden_members: `bool`
        Optional. True, if non-administrators can only get the list of bots and administrators in the chat.
    has_protected_content: `bool`
        Optional. True, if messages from the chat can't be forwarded to other chats.
    has_visible_history: `bool`
        Optional. True, if new chat members will have access to old messages; available only to chat administrators.
    sticker_set_name: `str`
        Optional. For supergroups, name of the group sticker set.
    can_set_sticker_set: `bool`
        Optional. True, if the bot can change the group sticker set.
    custom_emoji_sticker_set_name: `str`
        Optional. For supergroups, the name of the group's custom emoji sticker set.
    linked_chat_id: `int`
        Optional. Unique identifier for the linked chat, i.e. the discussion group identifier of a channel and vice versa.
    location: `ChatLocation`
        Optional. For supergroups, the location to which the supergroup is connected.
    rating: `dict`
        Optional. Rating of the user in a private chat. Raw dict.
    first_profile_audio: `dict`
        Optional. The first audio added to the profile of the user. Raw dict.
    unique_gift_colors: `dict`
        Optional. The color scheme based on a unique gift that must be used for the chat's name, message replies and link previews. Raw dict.
    paid_message_star_count: `int`
        Optional. The number of Telegram Stars a general user has to pay to send a message to the chat.
    """

    def __init__(self, data: dict):
        super().__init__(data)
        from ..message.message import Message

        self.accent_color_id = data.get("accent_color_id")
        self.max_reaction_count = data.get("max_reaction_count")
        self.birthdate = data.get("birthdate")
        self.business_intro = data.get("business_intro")
        self.business_location = data.get("business_location")
        self.business_opening_hours = data.get("business_opening_hours")
        self.personal_chat = parse(data, "personal_chat", Chat)
        self.parent_chat = parse(data, "parent_chat", Chat)
        self.available_reactions = data.get("available_reactions")
        self.background_custom_emoji_id = data.get("background_custom_emoji_id")
        self.profile_accent_color_id = data.get("profile_accent_color_id")
        self.profile_background_custom_emoji_id = data.get(
            "profile_background_custom_emoji_id")
        self.emoji_status_expiration_date = data.get(
            "emoji_status_expiration_date")
        self.pinned_message = parse(data, "pinned_message", Message)
        self.accepted_gift_types = data.get("accepted_gift_types")
        self.can_send_paid_media = data.get("can_send_paid_media")
        self.unrestrict_boost_count = data.get("unrestrict_boost_count")
        self.has_visible_history = data.get("has_visible_history")
        self.custom_emoji_sticker_set_name = data.get(
            "custom_emoji_sticker_set_name")
        self.rating = data.get("rating")
        self.first_profile_audio = data.get("first_profile_audio")
        self.unique_gift_colors = data.get("unique_gift_colors")
        self.paid_message_star_count = data.get("paid_message_star_count")
