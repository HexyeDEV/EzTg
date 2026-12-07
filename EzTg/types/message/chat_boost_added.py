from ..base import TelegramObject


class ChatBoostAdded(TelegramObject):
    """Service message: user boosted the chat.

    Attributes
    ----------
    boost_count: `int`
        Number of boosts added by the user.
    """

    def __init__(self, data):
        self.boost_count = data["boost_count"]
