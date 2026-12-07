from ..base import TelegramObject, parse, parse_list
from .photosize import PhotoSize


class VideoNote(TelegramObject):
    """Represents a video message (available in Telegram apps as of v.4.0).

    Attributes:
        file_id: `str`
            Unique identifier for this file.
        file_unique_id: `str`
            Unique file identifier, which is supposed to be the same over time and for different bots. Can't be used to download or reuse the file.
        length: `int`
            Video width and height as defined by sender.
        duration: `int`
            Duration of the video in seconds as defined by sender.
        thumb: `PhotoSize`
            Optional. Video thumbnail.
        file_size: `int`
            Optional. File size.
    thumbnail: `PhotoSize`
        Optional. Thumbnail. (`thumb` is kept as an alias.)
    """

    def __init__(self, data):
        self.file_id = data["file_id"]
        self.file_unique_id = data["file_unique_id"]
        self.length = data["length"]
        self.duration = data["duration"]
        self.thumbnail = parse(data, "thumbnail", PhotoSize) or parse(data, "thumb", PhotoSize)
        self.file_size = data.get("file_size")

    @property
    def thumb(self):
        """Alias of `thumbnail` (the field was renamed by Telegram in Bot API 6.6)."""
        return self.thumbnail
