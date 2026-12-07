Changelog
=========

0.3.2
-----

Added
~~~~~
* Message related classes (issue #25): ``PassportData`` (+ ``EncryptedPassportElement``, ``EncryptedCredentials``,
  ``PassportFile``), ``WebAppData``, ``ProximityAlertTriggered``, ``ForumTopicCreated``, ``ForumTopicEdited``,
  ``ForumTopicClosed``, ``ForumTopicReopened``, ``GeneralForumTopicHidden``, ``GeneralForumTopicUnhidden``,
  ``VideoChatScheduled``, ``VideoChatStarted``, ``VideoChatEnded``, ``VideoChatParticipantsInvited``,
  ``GiveawayCreated``, ``GiveawayWinners``, ``GiveawayCompleted``, ``SharedUser``, ``ChatBoostAdded``,
  ``RefundedPayment``, ``VideoQuality``.
* ``ChatFullInfo`` (issue #20), returned by ``TelegramClient.get_entity``.
* ``TelegramObject`` base class with ``to_dict()`` and ``repr``.
* ``send_message``: ``message_thread_id``, ``entities``, ``link_preview_options``, ``protect_content``, ``reply_parameters``.
* ~15 new ``Message`` fields; fields without a class yet are exposed as raw dicts.

Changed (synced with Bot API 10.5)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
* ``thumb`` -> ``thumbnail`` (``thumb`` kept as alias); ``Poll`` / ``PollOption`` new fields
  (``correct_option_ids`` ..., ``correct_option_id`` kept as alias); ``Video`` ``cover`` / ``start_timestamp`` /
  ``qualities``; ``SuccessfulPayment``, ``ExternalReplyInfo``, ``WriteAccessAllowed``, ``ChatShared``,
  ``MessageEntity``, ``User``, ``ChatPermissions``.
* ``UsersShared`` now holds ``users`` (list of ``SharedUser``); ``user_ids`` is a derived property.
* ``Message`` parsing is table driven and no longer drops empty objects such as ``forum_topic_closed: {}``.
* ``TelegramClient.send`` does not send parameters whose value is ``None``.
* ``unpin_chat_message``: ``message_id`` is optional.

Fixed
~~~~~
* ``MessageOrigin`` / ``MaybeInaccessibleMessage`` could not be instantiated; ``Message`` referenced undefined classes.
* ``Chat`` crashed when there was no pinned message; ``get_entity`` parsed the whole response instead of ``result``.
* ``ChatPermissions`` typos, ``Game`` without animation, ``MessageEntity`` missing ``length``,
  ``InlineKeyboard`` overwriting its input.
* ``start_polling``: ``getMe`` was not awaited, updates could be redelivered, API errors were not handled.
* ``get_me`` built ``User`` with the wrong arguments.
* ``setup.py`` did not package the subpackages.

Breaking
~~~~~~~~
* ``is_automaitc_forward`` -> ``is_automatic_forward``; ``sticket_set_name`` -> ``sticker_set_name``
  (the old names never worked).
* ``get_entity`` returns ``ChatFullInfo``.
