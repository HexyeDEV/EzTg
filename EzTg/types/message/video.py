from ..base import TelegramObject, parse, parse_list
from .photosize import PhotoSize
from .video_quality import VideoQuality


class Video(TelegramObject):
    """Represents a video file.

    Attributes
    ----------
    file_id: `str`
        Unique identifier for this file.
    file_unique_id: `str`
        Unique identifier for this file.
    width: `int`
        Video width as defined by sender.
    height: `int`
        Video height as defined by sender.
    duration: `int`
        Duration of the video in seconds as defined by sender.
    thumbnail: `PhotoSize`
        Optional. Video thumbnail.
    file_name: `str`
        Optional. Original filename as defined by sender.
    mime_type: `str`
        Optional. MIME type of the file as defined by sender.
    file_size: `int`
        Optional. File size.
    cover: `list of PhotoSize`
        Optional. Available sizes of the cover of the video in the message.
    start_timestamp: `int`
        Optional. Timestamp in seconds from which the video will play in the message.
    qualities: `list of VideoQuality`
        Optional. List of available qualities of the video.
    """

    def __init__(self, data):
        self.file_id = data["file_id"]
        self.file_unique_id = data["file_unique_id"]
        self.width = data["width"]
        self.height = data["height"]
        self.duration = data["duration"]
        self.thumbnail = parse(data, "thumbnail", PhotoSize) or parse(data, "thumb", PhotoSize)
        self.cover = parse_list(data, "cover", PhotoSize)
        self.start_timestamp = data.get("start_timestamp")
        self.qualities = parse_list(data, "qualities", VideoQuality)
        self.file_name = data.get("file_name")
        self.mime_type = data.get("mime_type")
        self.file_size = data.get("file_size")

    @property
    def thumb(self):
        """Alias of `thumbnail` (the field was renamed by Telegram in Bot API 6.6)."""
        return self.thumbnail
