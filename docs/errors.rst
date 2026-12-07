Responses and errors
====================

Every ``TelegramClient`` method that talks to the Bot API returns the **raw response** as a ``Parse`` object (a
``dict`` that also allows attribute access)::

   response = await bot.send_message(chat_id, "hi")

   if response.ok:
       print("sent, message id", response.result.message_id)
   else:
       print(response.error_code, response.description)

On success the interesting data is under ``result``; on failure ``ok`` is ``False`` and Telegram gives an
``error_code`` and a human readable ``description``. EzTg does **not** raise for a failed request, so check ``ok``
when it matters.

Common errors
-------------

.. list-table::
   :header-rows: 1
   :widths: 10 45 45

   * - Code
     - Description
     - Usual cause
   * - 400
     - ``Bad Request: can't parse entities``
     - The text contains characters that break the ``parse_mode``. Escape it or use ``parse_mode=None``.
   * - 400
     - ``Bad Request: message is not modified``
     - ``edit_message_text`` was called with the same text and keyboard.
   * - 400
     - ``Bad Request: chat not found``
     - Wrong ``chat_id``, or the user never started the bot.
   * - 401
     - ``Unauthorized``
     - Wrong or revoked token.
   * - 403
     - ``Forbidden: bot was blocked by the user``
     - The user blocked the bot; stop messaging them.
   * - 429
     - ``Too Many Requests: retry after N``
     - You are sending too fast. Wait ``response.parameters.retry_after`` seconds.

Exceptions raised by EzTg
-------------------------

* :class:`~EzTg.EzTg.TokenError` - raised by ``start_polling`` and ``get_me`` when the token is wrong.
* :class:`ValueError` - raised by ``get_entity`` when the chat cannot be fetched.
* Network problems (``aiohttp.ClientError``) are raised as they are by ``send``; ``start_polling`` retries them.

Handling rate limits
--------------------

::

   import asyncio

   async def send_safely(chat_id, text):
       while True:
           response = await bot.send_message(chat_id, text)
           if response.ok or response.error_code != 429:
               return response
           await asyncio.sleep(response.parameters.retry_after)
