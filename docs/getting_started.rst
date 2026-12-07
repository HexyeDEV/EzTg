Getting started
===============

A minimal bot
-------------

This bot answers ``/start`` and echoes every other text message::

   import asyncio
   import os

   from EzTg import TelegramClient

   bot = TelegramClient(os.environ["BOT_TOKEN"])


   async def on_message(update):
       message = update.message
       if message.text == "/start":
           await bot.send_message(message.chat.id, "Hello! Send me something.")
       elif message.text:
           await bot.send_message(message.chat.id, message.text, parse_mode=None)


   async def main():
       await bot.start_polling(on_message)


   asyncio.run(main())

What is going on
----------------

* :class:`~EzTg.EzTg.TelegramClient` is the only object you need to talk to Telegram. It is fully ``async``:
  every method is a coroutine, so you ``await`` it.
* :meth:`~EzTg.EzTg.TelegramClient.start_polling` asks Telegram for new updates in a loop (long polling) and calls
  your function for each one. It never returns, so run it as the last thing in your program.
* Your function receives the **raw update** exactly as Telegram sent it (see :doc:`updates`).
* Methods like ``send_message`` return the raw response of the Bot API (see :doc:`errors`).

Where to go next
----------------

* :doc:`updates` - receive messages, edits and button presses.
* :doc:`sending` - everything you can do with messages.
* :doc:`keyboards` - inline and reply keyboards.
* :doc:`types` - turn the raw dictionaries into typed objects (``Message``, ``Chat``, ``User`` ...).
* :doc:`errors` - what happens when a request fails.
* :doc:`raw_api` - call any Bot API method, even ones EzTg has no helper for.
