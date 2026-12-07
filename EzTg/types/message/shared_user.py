from ..base import TelegramObject, parse_list
from .photosize import PhotoSize


class SharedUser(TelegramObject):
    """This object contains information about a user that was shared with the bot using a KeyboardButtonRequestUsers button.

    Attributes
    ----------
    user_id: `int`
        Identifier of the shared user. The bot may not have access to the user and could be unable to use this identifier, unless the user is already known to the bot by some other means.
    first_name: `str`
        Optional. First name of the user, if the name was requested by the bot.
    last_name: `str`
        Optional. Last name of the user, if the name was requested by the bot.
    username: `str`
        Optional. Username of the user, if the username was requested by the bot.
    photo: `list of PhotoSize`
        Optional. Available sizes of the chat photo, if the photo was requested by the bot.
    """

    def __init__(self, data):
        self.user_id = data["user_id"]
        self.first_name = data.get("first_name")
        self.last_name = data.get("last_name")
        self.username = data.get("username")
        self.photo = parse_list(data, "photo", PhotoSize)
