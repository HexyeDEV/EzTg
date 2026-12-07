Working with types
==================

Every object returned by the Telegram Bot API is a plain Python class whose attributes
have the same names as the fields in the `Bot API documentation <https://core.telegram.org/bots/api>`_.
Optional fields that Telegram did not send are ``None``.

::

   from EzTg import Message, ChatFullInfo

   message = Message(update.message)       # update.message is the raw dict sent by Telegram
   print(message.from_.first_name)         # "from" is a Python keyword, so it is exposed as ``from_``
   if message.forum_topic_closed is not None:
       ...                                 # empty service objects are valid: compare with ``is not None``

   chat = await bot.get_entity(message.chat.id)   # returns a ChatFullInfo

Good to know
------------

* ``Message.chat`` is a :class:`~EzTg.types.chat.chat.Chat`; :meth:`TelegramClient.get_entity` returns a
  :class:`~EzTg.types.chat.chat.ChatFullInfo` (a ``Chat`` subclass) with every field of ``getChat``.
* Polymorphic objects (``MessageOrigin``, ``MaybeInaccessibleMessage``) return the matching subclass
  (``MessageOriginUser``, ``InaccessibleMessage`` ...) when you call them with the raw data.
* Every object has ``to_dict()`` and a readable ``repr``.
* Newer Bot API fields that do not have a dedicated class yet (``paid_media``, ``checklist``, ``gift``,
  ``suggested_post_*`` ...) are available as the raw ``dict`` sent by Telegram.
* ``thumb`` was renamed ``thumbnail`` by Telegram; ``thumb`` still works as an alias.
