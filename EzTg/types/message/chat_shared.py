from ..base import TelegramObject, parse_list
from .photosize import PhotoSize


class ChatShared(TelegramObject):
    """This object contains information about a chat that was shared with the bot using a KeyboardButtonRequestChat button.

    Attributes
    ----------
    request_id: `int`
        Identifier of the request.
    chat_id: `int`
        Identifier of the shared chat. The bot may not have access to the chat and could be unable to use this identifier, unless the chat is already known to the bot by some other means.
    title: `str`
        Optional. Title of the chat, if the title was requested by the bot.
    username: `str`
        Optional. Username of the chat, if the username was requested by the bot and available.
    photo: `list of PhotoSize`
        Optional. Available sizes of the chat photo, if the photo was requested by the bot.
    """

    def __init__(self, data):
        self.request_id = data["request_id"]
        self.chat_id = data["chat_id"]
        self.title = data.get("title")
        self.username = data.get("username")
        self.photo = parse_list(data, "photo", PhotoSize)
