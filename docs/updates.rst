Receiving updates
=================

``start_polling(callback, callback_query=None)`` accepts two functions:

* ``callback`` - called for every update that contains a ``message``.
* ``callback_query`` - called for every update that contains a ``callback_query`` (a press on an inline
  keyboard button). If you do not pass it, callback queries are ignored.

.. note::

   Other update kinds (``edited_message``, ``channel_post``, ``inline_query``, ``my_chat_member`` ...) are
   currently **not** dispatched by ``start_polling``. If you need them, call ``getUpdates`` yourself with
   :meth:`~EzTg.EzTg.TelegramClient.send` (see :doc:`raw_api`).

The update object
-----------------

Each callback gets one update as a ``Parse`` object: a ``dict`` whose keys can also be read as attributes.
Missing keys give ``None`` instead of raising::

   async def on_message(update):
       message = update.message            # same as update["message"]
       print(update.update_id)
       print(message.chat.id, message.text)
       print(message.photo)                # None when the message has no photo

``from`` is a reserved word in Python, so read it with brackets::

   user = update.message["from"]
   print(user.first_name, user.id)

Typed objects
-------------

If you prefer real classes, wrap the raw data::

   from EzTg import Message

   async def on_message(update):
       message = Message(update.message)
       print(message.from_.first_name)     # `from` is exposed as `from_`
       if message.poll is not None:
           print(message.poll.question)

See :doc:`types` for details.

Callback queries
----------------

::

   async def on_callback(update):
       query = update.callback_query
       await bot.send("answerCallbackQuery",
                      callback_query_id=query.id,
                      text=f"You pressed {query.data}")

   await bot.start_polling(on_message, on_callback)

Always answer a callback query, otherwise the button shows a loading spinner for a while. A full example with
buttons is in :doc:`keyboards`.

Concurrency and errors
----------------------

Every update is handled in its own :class:`asyncio.Task`, so a slow handler never blocks the next update, and
handlers may run at the same time.

An exception raised inside a handler does **not** stop the bot, but it is only reported by asyncio as
``Task exception was never retrieved``. Wrap your handler if you want proper logging::

   import logging

   def safe(handler):
       async def wrapper(update):
           try:
               await handler(update)
           except Exception:
               logging.exception("Error while handling update %s", update.update_id)
       return wrapper

   await bot.start_polling(safe(on_message), safe(on_callback))

If Telegram or the network returns an error while polling, EzTg waits three seconds and tries again. A wrong
token raises :class:`~EzTg.EzTg.TokenError` when polling starts.
