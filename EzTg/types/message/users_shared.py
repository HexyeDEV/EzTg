from ..base import TelegramObject, parse_list
from .shared_user import SharedUser


class UsersShared(TelegramObject):
    """This object contains information about the users whose identifiers were shared with the bot using a KeyboardButtonRequestUsers button.

    Attributes
    ----------
    request_id: `int`
        Identifier of the request.
    users: `list of SharedUser`
        Information about users shared with the bot.
    """

    def __init__(self, data):
        self.request_id = data["request_id"]
        self.users = parse_list(data, "users", SharedUser)

    @property
    def user_ids(self):
        """Identifiers of the shared users (kept for backward compatibility)."""
        return [user.user_id for user in self.users]
