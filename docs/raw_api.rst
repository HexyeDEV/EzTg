Calling any Bot API method
==========================

EzTg ships helpers for the most common methods, but the Bot API has many more. Instead of waiting for a helper,
use :meth:`~EzTg.EzTg.TelegramClient.send`: the first argument is the method name exactly as written in the
`Bot API documentation <https://core.telegram.org/bots/api>`_, the keyword arguments are its parameters::

   await bot.send("sendDice", chat_id=chat_id, emoji="🎲")
   await bot.send("setMyCommands", commands=[
       {"command": "start", "description": "Start the bot"},
       {"command": "help", "description": "Show help"},
   ])
   await bot.send("banChatMember", chat_id=chat_id, user_id=user_id)

Good to know
------------

* Parameters set to ``None`` are not sent, so you can pass optional values conditionally.
* ``InlineKeyboard`` and ``ReplyKeyboardMarkup`` objects are converted automatically.
* The return value is the raw response (see :doc:`errors`). Wrap ``response.result`` in a typed class if you want
  one, e.g. ``Message(response.result)`` for ``sendMessage``-like methods.
* Requests are JSON, so local file uploads are not possible (use ``file_id`` or URLs).

Polling manually
----------------

If you need update types that ``start_polling`` does not dispatch, write your own loop::

   offset = None
   while True:
       response = await bot.send("getUpdates", offset=offset, timeout=30,
                                 allowed_updates=["message", "edited_message", "inline_query"])
       for update in response.result:
           offset = update.update_id + 1
           ...
