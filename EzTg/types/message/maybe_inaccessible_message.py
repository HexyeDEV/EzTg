from ..base import TelegramObject
from ..chat.chat import Chat


class MaybeInaccessibleMessage(TelegramObject):
    """This object describes a message that can be inaccessible to the bot. Calling `MaybeInaccessibleMessage(data)` returns either a `Message` or an `InaccessibleMessage`."""

    def __new__(cls, data=None):
        if cls is MaybeInaccessibleMessage:
            if data.get("date") == 0:
                return InaccessibleMessage(data)
            from .message import Message  # lazy: Message imports this module
            return Message(data)
        return super().__new__(cls)


class InaccessibleMessage(MaybeInaccessibleMessage):
    """This object describes a message that was deleted or is otherwise inaccessible to the bot.

    Attributes
    ----------
    chat: `Chat`
        Chat the message belonged to.
    message_id: `int`
        Unique message identifier inside the chat.
    date: `int`
        Always 0. The field can be used to differentiate regular and inaccessible messages."""

    def __init__(self, data):
        self.chat = Chat(data["chat"])
        self.message_id = data["message_id"]
        self.date = data["date"]
