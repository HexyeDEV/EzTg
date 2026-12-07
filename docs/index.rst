.. EzTg documentation master file, created by
   sphinx-quickstart on Mon Dec 26 23:10:21 2022.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Welcome to EzTg's documentation!
================================

EzTg is a small, fully asynchronous wrapper for the `Telegram Bot API <https://core.telegram.org/bots/api>`_.
It stays close to the official API: parameters and objects have the same names as in the Telegram documentation,
and anything EzTg has no helper for can be called with :meth:`~EzTg.EzTg.TelegramClient.send`.

.. code-block:: python

   import asyncio
   from EzTg import TelegramClient

   bot = TelegramClient("TOKEN")

   async def on_message(update):
       message = update.message
       if message.text == "/start":
           await bot.send_message(message.chat.id, "Hello World!")

   asyncio.run(bot.start_polling(on_message))

.. toctree::
   :maxdepth: 2
   :caption: User guide

   installation
   getting_started
   updates
   sending
   keyboards
   types
   errors
   raw_api

.. toctree::
   :maxdepth: 2
   :caption: Reference

   modules
   changelog

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
