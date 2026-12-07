from ..base import EmptyObject, TelegramObject


class ForumTopicCreated(TelegramObject):
    """Service message: forum topic created.

    Attributes
    ----------
    name: `str`
        Name of the topic.
    icon_color: `int`
        Color of the topic icon in RGB format.
    icon_custom_emoji_id: `str`
        Optional. Unique identifier of the custom emoji shown as the topic icon.
    is_name_implicit: `bool`
        Optional. True, if the name of the topic wasn't specified explicitly by its creator and likely needs to be changed by the bot.
    """

    def __init__(self, data):
        self.name = data["name"]
        self.icon_color = data["icon_color"]
        self.icon_custom_emoji_id = data.get("icon_custom_emoji_id")
        self.is_name_implicit = data.get("is_name_implicit")


class ForumTopicEdited(TelegramObject):
    """Service message: forum topic edited.

    Attributes
    ----------
    name: `str`
        Optional. New name of the topic, if it was edited.
    icon_custom_emoji_id: `str`
        Optional. New identifier of the custom emoji shown as the topic icon, if it was edited; an empty string if the icon was removed.
    """

    def __init__(self, data):
        self.name = data.get("name")
        self.icon_custom_emoji_id = data.get("icon_custom_emoji_id")


class ForumTopicClosed(EmptyObject):
    """Service message: forum topic closed. Currently holds no information."""


class ForumTopicReopened(EmptyObject):
    """Service message: forum topic reopened. Currently holds no information."""


class GeneralForumTopicHidden(EmptyObject):
    """Service message: the 'General' forum topic hidden. Currently holds no information."""


class GeneralForumTopicUnhidden(EmptyObject):
    """Service message: the 'General' forum topic unhidden. Currently holds no information."""
