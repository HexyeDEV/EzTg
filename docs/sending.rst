Sending and managing messages
=============================

All the examples assume ``bot = TelegramClient("TOKEN")`` and run inside an ``async`` function.

Text messages
-------------

::

   await bot.send_message(chat_id, "Hello *world*")

``chat_id`` is the numeric id of a chat (``message.chat.id``) or the ``@username`` of a public channel.

Formatting
~~~~~~~~~~

``parse_mode`` defaults to ``"Markdown"`` (the legacy Markdown flavour). Pass ``"MarkdownV2"`` or ``"HTML"`` to
use those instead, or ``None`` to send plain text::

   await bot.send_message(chat_id, "<b>bold</b> and <i>italic</i>", parse_mode="HTML")
   await bot.send_message(chat_id, "1 * 2 = 2", parse_mode=None)   # no formatting, no escaping needed

.. tip::

   With any parse mode, characters such as ``_ * [ ] ( ) ~ ` > # + - = | { } . !`` can have a special meaning
   (``MarkdownV2`` needs them escaped). If Telegram answers *can't parse entities*, escape the text or use
   ``parse_mode=None``. You can also pass ``entities=[...]`` instead of a parse mode.

Replying, topics and options
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

::

   # reply to a message
   await bot.send_message(chat_id, "Got it", reply_parameters={"message_id": message.message_id})

   # send into a forum topic
   await bot.send_message(chat_id, "Hi topic", message_thread_id=12)

   # silent message, not forwardable, without link preview
   await bot.send_message(chat_id, "https://example.com",
                          disable_notification=True,
                          protect_content=True,
                          link_preview_options={"is_disabled": True})

``reply_to_message_id`` and ``disable_web_page_preview`` still work but Telegram has replaced them with
``reply_parameters`` and ``link_preview_options``.

Editing, deleting, forwarding, copying
--------------------------------------

::

   sent = await bot.send_message(chat_id, "Loading...")
   message_id = sent.result.message_id

   await bot.edit_message_text(chat_id, message_id, "Done!")
   await bot.forward_message(other_chat_id, chat_id, message_id)
   await bot.copy_message(other_chat_id, chat_id, message_id)      # like forward, without the "forwarded from" header
   await bot.delete_message(chat_id, message_id)

``edit_message_text`` also edits messages sent through inline mode: pass ``inline_message_id`` and set ``chat_id`` and
``message_id`` to ``None``::

   await bot.edit_message_text(None, None, "Done!", inline_message_id=inline_id)

Pinning
-------

::

   await bot.pin_chat_message(chat_id, message_id, disable_notification=True)
   await bot.unpin_chat_message(chat_id, message_id)
   await bot.unpin_chat_message(chat_id)        # unpins the most recent pinned message

Chats and invite links
----------------------

::

   me = await bot.get_me()                      # -> User
   chat = await bot.get_entity(chat_id)         # -> ChatFullInfo
   print(chat.title, chat.permissions.can_send_messages)

   link = await bot.create_chat_invite_link(chat_id, name="Launch", member_limit=50)
   print(link.result.invite_link)

   await bot.leave_chat(chat_id)

``get_entity`` raises :class:`ValueError` with Telegram's description when the chat cannot be found or the bot has
no access to it.

Photos, documents and other media
---------------------------------

EzTg has no dedicated helpers for ``sendPhoto``, ``sendDocument`` ... yet, but you can use the generic
:meth:`~EzTg.EzTg.TelegramClient.send` method with a ``file_id`` that Telegram already knows, or with a public
URL::

   await bot.send("sendPhoto", chat_id=chat_id, photo="https://example.com/cat.jpg", caption="A cat")
   await bot.send("sendDocument", chat_id=chat_id, document=file_id)

.. important::

   Requests are sent as JSON, so **uploading a local file is not supported** (that needs ``multipart/form-data``).
   Use a ``file_id`` or a URL.

Reading who wrote a message
---------------------------

::

   author_id = await bot.get_author_id(update.message)
   chat_id = await bot.get_chat_id(update.message)
   sender = await bot.get_sender_object(update.message)    # -> User
