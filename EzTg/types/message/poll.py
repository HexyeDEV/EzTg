from ..base import TelegramObject, parse_list
from .messageentity import MessageEntity
from .polloption import PollOption


class Poll(TelegramObject):
    """This object contains information about a poll.

    Attributes
    ----------
    id: `str`
        Unique poll identifier.
    question: `str`
        Poll question, 1-300 characters.
    options: `List[PollOption]`
        List of poll options.
    total_voter_count: `int`
        Total number of users that voted in the poll.
    is_closed: `bool`
        True, if the poll is closed.
    is_anonymous: `bool`
        True, if the poll is anonymous.
    type: `str`
        Poll type, currently can be “regular” or “quiz”.
    allows_multiple_answers: `bool`
        True, if the poll allows multiple answers.
    correct_option_id: `int`
        Optional. 0-based identifier of the correct answer option. Available only for polls in the quiz mode, which are closed, or was sent (not forwarded) by the bot or to the private chat with the bot.
    explanation: `str`
        Optional. Text that is shown when a user chooses an incorrect answer or taps on the lamp icon in a quiz-style poll, 0-200 characters.
    explanation_entities: `List[MessageEntity]`
        Optional. Special entities like usernames, URLs, bot commands, etc. that appear in the explanation.
    open_period: `int`
        Optional. Amount of time in seconds the poll will be active after creation.
    close_date: `int`
        Optional. Point in time (Unix timestamp) when the poll will be automatically closed.
    question_entities: `list of MessageEntity`
        Optional. Special entities that appear in the question.
    allows_revoting: `bool`
        True, if the poll allows to change the chosen answer options.
    members_only: `bool`
        True, if only members of the chat can vote.
    country_codes: `list of str`
        Optional. Two-letter ISO 3166-1 alpha-2 codes of the countries whose users can vote.
    correct_option_ids: `list of int`
        Optional. 0-based identifiers of the correct answer options (quiz polls). `correct_option_id` returns the first one.
    explanation_media: `dict`
        Optional. Media attached to the explanation; raw `PollMedia`.
    description: `str`
        Optional. Description of the poll.
    description_entities: `list of MessageEntity`
        Optional. Special entities that appear in the description.
    media: `dict`
        Optional. Media attached to the poll; raw `PollMedia`.
    """

    def __init__(self, data):
        self.id = data["id"]
        self.question = data["question"]
        self.question_entities = parse_list(data, "question_entities", MessageEntity)
        self.options = parse_list(data, "options", PollOption)
        self.total_voter_count = data["total_voter_count"]
        self.is_closed = data["is_closed"]
        self.is_anonymous = data["is_anonymous"]
        self.type = data["type"]
        self.allows_multiple_answers = data["allows_multiple_answers"]
        self.allows_revoting = data.get("allows_revoting")
        self.members_only = data.get("members_only")
        self.country_codes = data.get("country_codes")
        self.correct_option_ids = data.get("correct_option_ids")
        self.explanation = data.get("explanation")
        self.explanation_entities = parse_list(data, "explanation_entities", MessageEntity)
        self.explanation_media = data.get("explanation_media")  # PollMedia, not modelled yet
        self.open_period = data.get("open_period")
        self.close_date = data.get("close_date")
        self.description = data.get("description")
        self.description_entities = parse_list(data, "description_entities", MessageEntity)
        self.media = data.get("media")  # PollMedia, not modelled yet

    @property
    def correct_option_id(self):
        """First correct option (kept for backward compatibility with `correct_option_id`)."""
        ids = self.correct_option_ids
        return ids[0] if ids else None
