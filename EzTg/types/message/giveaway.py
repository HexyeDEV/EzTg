from ..base import TelegramObject, parse, parse_list
from ..chat.chat import Chat
from ..user.user import User


class Giveaway(TelegramObject):
    """This object represents a message about a scheduled giveaway.

    Attributes
    ----------
    chats: `list of Chat`
        The list of chats which the user must join to participate in the giveaway.
    winners_selection_date: `int`
        Point in time (Unix timestamp) when winners of the giveaway will be selected.
    winner_count: `int`
        The number of users which are supposed to be selected as winners of the giveaway.
    only_new_members: `bool`
        Optional. True, if only users who join the chats after the giveaway started should be eligible to win.
    has_public_winners: `bool`
        Optional. True, if the list of giveaway winners will be visible to everyone.
    prize_description: `str`
        Optional. Description of additional giveaway prize.
    country_codes: `list of str`
        Optional. Two-letter ISO 3166-1 alpha-2 country codes of the countries from which eligible users must come. If empty, all users can participate.
    prize_star_count: `int`
        Optional. The number of Telegram Stars to be split between giveaway winners; for Telegram Star giveaways only.
    premium_subscription_month_count: `int`
        Optional. The number of months the Telegram Premium subscription won from the giveaway will be active for.
    """

    def __init__(self, data):
        self.chats = parse_list(data, "chats", Chat)
        self.winners_selection_date = data["winners_selection_date"]
        self.winner_count = data["winner_count"]
        self.only_new_members = data.get("only_new_members")
        self.has_public_winners = data.get("has_public_winners")
        self.prize_description = data.get("prize_description")
        self.country_codes = data.get("country_codes")
        self.prize_star_count = data.get("prize_star_count")
        self.premium_subscription_month_count = data.get(
            "premium_subscription_month_count")


class GiveawayCreated(TelegramObject):
    """Service message: a scheduled giveaway was created.

    Attributes
    ----------
    prize_star_count: `int`
        Optional. The number of Telegram Stars to be split between giveaway winners; for Telegram Star giveaways only.
    """

    def __init__(self, data):
        self.prize_star_count = data.get("prize_star_count")


class GiveawayWinners(TelegramObject):
    """This object represents a message about the completion of a giveaway with public winners.

    Attributes
    ----------
    chat: `Chat`
        The chat that created the giveaway.
    giveaway_message_id: `int`
        Identifier of the message with the giveaway in the chat.
    winners_selection_date: `int`
        Point in time (Unix timestamp) when winners of the giveaway were selected.
    winner_count: `int`
        Total number of winners in the giveaway.
    winners: `list of User`
        List of up to 100 winners of the giveaway.
    additional_chat_count: `int`
        Optional. The number of other chats the user had to join in order to be eligible for the giveaway.
    prize_star_count: `int`
        Optional. The number of Telegram Stars that were split between giveaway winners; for Telegram Star giveaways only.
    premium_subscription_month_count: `int`
        Optional. The number of months the Telegram Premium subscription won from the giveaway will be active for.
    unclaimed_prize_count: `int`
        Optional. Number of undistributed prizes.
    only_new_members: `bool`
        Optional. True, if only users who had joined the chats after the giveaway started were eligible to win.
    was_refunded: `bool`
        Optional. True, if the giveaway was canceled because the payment for it was refunded.
    prize_description: `str`
        Optional. Description of additional giveaway prize.
    """

    def __init__(self, data):
        self.chat = Chat(data["chat"])
        self.giveaway_message_id = data["giveaway_message_id"]
        self.winners_selection_date = data["winners_selection_date"]
        self.winner_count = data["winner_count"]
        self.winners = parse_list(data, "winners", User)
        self.additional_chat_count = data.get("additional_chat_count")
        self.prize_star_count = data.get("prize_star_count")
        self.premium_subscription_month_count = data.get(
            "premium_subscription_month_count")
        self.unclaimed_prize_count = data.get("unclaimed_prize_count")
        self.only_new_members = data.get("only_new_members")
        self.was_refunded = data.get("was_refunded")
        self.prize_description = data.get("prize_description")


class GiveawayCompleted(TelegramObject):
    """Service message: a giveaway without public winners was completed.

    Attributes
    ----------
    winner_count: `int`
        Number of winners in the giveaway.
    unclaimed_prize_count: `int`
        Optional. Number of undistributed prizes.
    giveaway_message: `Message`
        Optional. Message with the giveaway that was completed, if it wasn't deleted.
    is_star_giveaway: `bool`
        Optional. True, if the giveaway is a Telegram Star giveaway.
    """

    def __init__(self, data):
        from .message import Message  # lazy: Message imports this module

        self.winner_count = data["winner_count"]
        self.unclaimed_prize_count = data.get("unclaimed_prize_count")
        self.giveaway_message = parse(data, "giveaway_message", Message)
        self.is_star_giveaway = data.get("is_star_giveaway")
