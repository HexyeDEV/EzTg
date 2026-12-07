Keyboards
=========

Telegram has two kinds of keyboards. Both are built with a small helper class and passed as ``reply_markup``;
EzTg converts them for you.

Inline keyboards
----------------

Buttons attached to the message itself. A button either opens a URL or sends a *callback query* to your bot::

   from EzTg import TelegramClient, InlineKeyboard
   import asyncio

   bot = TelegramClient("TOKEN")


   async def on_message(update):
       message = update.message
       if message.text == "/start":
           keyboard = InlineKeyboard()
           keyboard.url("Google", "https://google.com")        # same row
           keyboard.callback("Click me", "click1")             # same row
           keyboard.url_new_row("GitHub", "https://github.com")        # starts a new row
           keyboard.callback_new_row("Click me too", "click2")         # starts a new row
           await bot.send_message(message.chat.id, "Hello World!", reply_markup=keyboard)


   async def on_callback(update):
       query = update.callback_query
       if query.data == "click1":
           await bot.send("answerCallbackQuery", callback_query_id=query.id,
                          text="You clicked the first button!")
       elif query.data == "click2":
           await bot.send("answerCallbackQuery", callback_query_id=query.id,
                          text="You clicked the second button!", show_alert=True)


   async def main():
       await bot.start_polling(on_message, on_callback)


   asyncio.run(main())

* ``url(text, url)`` / ``url_new_row(text, url)`` - a link button.
* ``callback(text, callback_data)`` / ``callback_new_row(text, callback_data)`` - a callback button.
  ``callback_data`` can be at most 64 bytes.
* Buttons are laid out from the first row to the last; ``*_new_row`` starts a new row, the other methods add to
  the current one.

A keyboard that Telegram sent back to you (``update.message.reply_markup``) can be loaded with
``InlineKeyboard(update.message.reply_markup)`` and modified.

Reply keyboards
---------------

A keyboard that replaces the user's normal keyboard. Pressing a button sends its text as a normal message::

   from EzTg import ReplyKeyboardMarkup

   keyboard = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True,
                                  input_field_placeholder="Pick an option")
   keyboard.add("Yes")
   keyboard.add("No")
   keyboard.add_new_row("Share my phone", request_contact=True)
   keyboard.add_new_row("Share my location", request_location=True)

   await bot.send_message(chat_id, "Do you agree?", reply_markup=keyboard)

Constructor options: ``is_persistent``, ``resize_keyboard``, ``one_time_keyboard``, ``selective``,
``input_field_placeholder``. Buttons support ``request_contact``, ``request_location``, ``request_poll``,
``request_user``, ``request_chat`` and ``web_app`` (only the options you set are sent).

Removing a reply keyboard
~~~~~~~~~~~~~~~~~~~~~~~~~

Pass a plain dictionary instead of a helper object::

   await bot.send_message(chat_id, "Keyboard removed.", reply_markup={"remove_keyboard": True})

Plain dictionaries are always accepted as ``reply_markup``, so any markup Telegram supports (``force_reply`` ...)
can be sent even without a helper class.

API reference
-------------

The full parameter lists are in :doc:`EzTg.types` (``EzTg.types.inlinekeyboard`` and ``EzTg.types.replykeyboardmarkup``).
