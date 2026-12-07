from ..base import TelegramObject, parse, parse_list
from ..chat.chat import Chat
from ..user.user import User
from .messageentity import MessageEntity


class PollOption(TelegramObject):
    """Represents one answer option in a poll.

    Attributes
    ----------
    text: `str`
        Option text, 1-100 characters.
    voter_count: `int`
        Number of users that voted for this option
    text_entities: `list of MessageEntity`
        Optional. Special entities that appear in the option text.
    media: `dict`
        Optional. Media attached to the option; raw `PollMedia` (no dedicated class yet).
    added_by_user: `User`
        Optional. User who added the option, if it was added by a user.
    added_by_chat: `Chat`
        Optional. Chat that added the option, if it was added by a chat.
    addition_date: `int`
        Optional. Point in time (Unix timestamp) when the option was added.
    """

    def __init__(self, data):
        self.text = data["text"]
        self.text_entities = parse_list(data, "text_entities", MessageEntity)
        self.media = data.get("media")  # PollMedia, not modelled yet
        self.voter_count = data["voter_count"]
        self.added_by_user = parse(data, "added_by_user", User)
        self.added_by_chat = parse(data, "added_by_chat", Chat)
        self.addition_date = data.get("addition_date")
