Installation
============

EzTg needs Python 3.6 or newer. It depends on ``aiohttp`` (installed automatically).

.. code-block:: console

   pip install EzTg

To get the development version straight from GitHub:

.. code-block:: console

   pip install git+https://github.com/HexyeDEV/EzTg.git

Getting a bot token
-------------------

Every bot is identified by a token. To get one, talk to `@BotFather <https://t.me/BotFather>`_ on Telegram,
send ``/newbot`` and follow the instructions. The token looks like ``123456789:AAH...``.

.. warning::

   Treat the token like a password. Do not commit it to git; read it from an environment variable instead::

      import os
      from EzTg import TelegramClient

      bot = TelegramClient(os.environ["BOT_TOKEN"])
