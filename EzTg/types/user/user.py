from ..base import TelegramObject


class User(TelegramObject):
    """Represents a Telegram user or bot.

    Attributes
    ----------
    id: `int`
        The unique identifier for this user or bot.
    is_bot: `bool`
        True, if this user is a bot.
    first_name: `str`
        User's or bot's first name.
    last_name: `str`
        Optional. User's or bot's last name.
    username: `str`
        Optional. User's or bot's username.
    language_code: `str`
        Optional. IETF language tag of the user's language.
    is_premium: `bool`
        Optional. True, if this user is a Telegram Premium user.
    added_to_attachment_menu: `bool`
        Optional. True, if this user added the bot to the attachment menu.
    can_join_groups: `bool`
        Optional. True, if the bot can be invited to groups. Returned only in getMe.
    can_read_all_group_messages: `bool`
        Optional. True, if privacy mode is disabled for the bot. Returned only in getMe.
    supports_inline_queries: `bool`
        Optional. True, if the bot supports inline queries. Returned only in getMe.
    can_connect_to_business: `bool`
        Optional. True, if the bot can be connected to a Telegram Business account to receive its messages. Returned only in getMe.
    has_main_web_app: `bool`
        Optional. True, if the bot has a main Web App. Returned only in getMe.
    """

    def __init__(self, data):
        self.id = data["id"]
        self.is_bot = data["is_bot"]
        self.first_name = data["first_name"]
        self.last_name = data.get("last_name")
        self.username = data.get("username")
        self.language_code = data.get("language_code")
        self.is_premium = data.get("is_premium")
        self.added_to_attachment_menu = data.get("added_to_attachment_menu")
        self.can_join_groups = data.get("can_join_groups")
        self.can_read_all_group_messages = data.get(
            "can_read_all_group_messages")
        self.supports_inline_queries = data.get("supports_inline_queries")
        self.can_connect_to_business = data.get("can_connect_to_business")
        self.has_main_web_app = data.get("has_main_web_app")
