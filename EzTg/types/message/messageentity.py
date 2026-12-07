from ..base import TelegramObject, parse
from ..user.user import User


class MessageEntity(TelegramObject):
    """This object represents one special entity in a text message. For example, hashtags, usernames, URLs, etc.

    Attributes
    ----------
    type: `str`
        Type of the entity. Can be mention (@username), hashtag, cashtag, bot_command, url, email, phone_number, bold (bold text), italic (italic text), underline (underlined text), strikethrough (strikethrough text), code (monowidth string), pre (monowidth block), text_link (for clickable text URLs), text_mention (for users without usernames).
    offset: `int`
        Offset in UTF-16 code units to the start of the entity.
    url: `str`
        Optional. For “text_link” only, URL that will be opened after user taps on the text.
    user: `User`
        Optional. For “text_mention” only, the mentioned user.
    language: `str`
        Optional. For “pre” only, the programming language of the entity text.
    custom_emoji_id: `str`
        Optional. For “custom_emoji” only, unique identifier of the custom emoji.
    length: `int`
        Length of the entity in UTF-16 code units.
    unix_time: `int`
        Optional. For `date_time` entities, the Unix time associated with the entity.
    date_time_format: `str`
        Optional. For `date_time` entities, the string that defines the formatting of the date and time.
    """

    def __init__(self, data):
        self.type = data["type"]
        self.offset = data["offset"]
        self.length = data["length"]
        self.url = data.get("url")
        self.user = parse(data, "user", User)
        self.language = data.get("language")
        self.custom_emoji_id = data.get("custom_emoji_id")
        self.unix_time = data.get("unix_time")
        self.date_time_format = data.get("date_time_format")
