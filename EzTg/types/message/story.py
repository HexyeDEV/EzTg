from ..base import TelegramObject
from ..chat.chat import Chat


class Story(TelegramObject):
    """This object represents a story.

    Attributes
    ----------
    chat: `Chat`
        Chat that posted the story.
    id: `int`
        Unique identifier for the story in the chat.
    """

    def __init__(self, data):
        self.chat = Chat(data["chat"])
        self.id = data["id"]
