from ..base import EmptyObject, TelegramObject, parse_list
from ..user.user import User


class VideoChatScheduled(TelegramObject):
    """Service message: video chat scheduled.

    Attributes
    ----------
    start_date: `int`
        Point in time (Unix timestamp) when the video chat is supposed to be started by a chat administrator.
    """

    def __init__(self, data):
        self.start_date = data["start_date"]


class VideoChatStarted(EmptyObject):
    """Service message: video chat started. Currently holds no information."""


class VideoChatEnded(TelegramObject):
    """Service message: video chat ended.

    Attributes
    ----------
    duration: `int`
        Video chat duration in seconds.
    """

    def __init__(self, data):
        self.duration = data["duration"]


class VideoChatParticipantsInvited(TelegramObject):
    """Service message: new participants invited to a video chat.

    Attributes
    ----------
    users: `list of User`
        New members that were invited to the video chat.
    """

    def __init__(self, data):
        self.users = parse_list(data, "users", User)
