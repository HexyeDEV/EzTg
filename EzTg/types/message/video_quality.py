from ..base import TelegramObject


class VideoQuality(TelegramObject):
    """This object represents a video file of a specific quality.

    Attributes
    ----------
    file_id: `str`
        Identifier for this file, which can be used to download or reuse the file.
    file_unique_id: `str`
        Unique identifier for this file, same over time and for different bots.
    width: `int`
        Video width.
    height: `int`
        Video height.
    codec: `str`
        Codec that was used to encode the video, for example `h264`, `h265` or `av01`.
    file_size: `int`
        Optional. File size in bytes.
    """

    def __init__(self, data):
        self.file_id = data["file_id"]
        self.file_unique_id = data["file_unique_id"]
        self.width = data["width"]
        self.height = data["height"]
        self.codec = data["codec"]
        self.file_size = data.get("file_size")
