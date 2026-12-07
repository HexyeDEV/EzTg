from ..base import TelegramObject
from ..user.user import User


class ProximityAlertTriggered(TelegramObject):
    """Service message: a user in the chat triggered another user's proximity alert while sharing Live Location.

    Attributes
    ----------
    traveler: `User`
        User that triggered the alert.
    watcher: `User`
        User that set the alert.
    distance: `int`
        The distance between the users.
    """

    def __init__(self, data):
        self.traveler = User(data["traveler"])
        self.watcher = User(data["watcher"])
        self.distance = data["distance"]
