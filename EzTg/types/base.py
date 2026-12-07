"""Shared helpers for every Telegram object class."""


def parse(data, key, cls):
    """Return ``cls(data[key])`` or ``None`` when the key is absent.

    Uses an ``is None`` check on purpose: several Telegram objects
    (``ForumTopicClosed``, ``Story`` ...) are legitimately sent as ``{}``.
    """
    value = data.get(key)
    return None if value is None else cls(value)


def parse_list(data, key, cls):
    """Return ``[cls(x) for x in data[key]]`` or ``None`` when absent."""
    value = data.get(key)
    return None if value is None else [cls(item) for item in value]


class TelegramObject:
    """Base class of all the objects returned by the Telegram Bot API."""

    def to_dict(self):
        """Return the object as a (recursive) plain ``dict``, ``None`` fields skipped."""

        def convert(value):
            if isinstance(value, TelegramObject):
                return value.to_dict()
            if isinstance(value, list):
                return [convert(v) for v in value]
            return value

        return {
            ("from" if k == "from_" else k): convert(v)
            for k, v in vars(self).items() if v is not None
        }

    def __repr__(self):
        fields = ", ".join(f"{k}={v!r}" for k, v in vars(self).items()
                           if v is not None)
        return f"{type(self).__name__}({fields})"


class EmptyObject(TelegramObject):
    """Base for Telegram objects that "currently hold no information"."""

    def __init__(self, data=None):
        pass
