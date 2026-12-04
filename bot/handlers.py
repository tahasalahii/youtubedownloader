# from bot.keyboards import download_type_keyboard
# from urllib.parse import urlparse
# from telegram import ReplyKeyboardRemove
# from services.youtube import procces_youtube


# async def start(update, context):

#     context.user_data.clear()

#     context.user_data["state"] = "waiting_for_link"

#     await update.message.reply_text(
#         "Hello! Welcome to YOUTUBE DOWNLOADER.\n" "Please send your link.",
#         reply_markup=ReplyKeyboardRemove(),
#     )


# async def receive_link(update, context):
#     url = update.message.text.strip()

#     parsed_url = urlparse(url)

#     valid_domains = ["youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com"]

#     if (
#         parsed_url.scheme not in ("http", "https")
#         or parsed_url.hostname not in valid_domains
#     ):
#         await update.message.reply_text(
#             "Invalid YouTube Link!❌\n" "please send a valid YouTube link."
#         )
#         return

#     context.user_data["url"] = url

#     context.user_data["state"] = "waiting_for_type"

#     await update.message.reply_text(
#         "Link Recieved!✅\n" "Do you want to download video or audio?",
#         reply_markup=download_type_keyboard(),
#     )


# async def choose_type(update, context):
#     choice = update.message.text

#     if choice == "VIDEO🎬":
#         download_type = "video"
#     elif choice == "AUDIO🎵":
#         download_type = "audio"
#     else:
#         return

#     context.user_data["download_type"] = download_type
#     context.user_data["state"] = "ready_to_process"
#     await update.message.reply_text("Processing...⏳")

#     result = procces_youtube(context.user_data["url"], download_type)

#     if result["success"]:
#         await update.message.reply_text(
#             f"Title: {result['title']}\n"
#             f"Duratin: {result['duration']} sec\n"
#             f"Type: {result['download_type']}"
#         )

#     else:
#         await update.message.reply_text("Could not process this link.❌")


# async def handle_message(update, context):
#     text = update.message.text.strip()

#     if context.user_data.get("state") == "waiting_for_link":
#         await receive_link(update, context)
#     elif context.user_data.get("state") == "waiting_for_type":
#         await choose_type(update, context)
#     elif context.user_data.get("state") == "Ready to process":
#         await choose_type(update, context)
#     else:
#         await update.message.reply_text("Please send /start to begins")


# import asyncio
# from pathlib import Path
# from urllib.parse import urlparse
# from telegram import ReplyKeyboardRemove
# from bot.keyboards import (
#     audio_quality_keyboard,
#     download_type_keyboard,
#     video_quality_keyboard,
# )
# from services.youtube import download_youtube_media, procces_youtube


# async def start(update, context):
#     context.user_data.clear()
#     context.user_data["state"] = "waiting_for_link"

#     await update.message.reply_text(
#         "Hello! Welcome to YOUTUBE DOWNLOADER.\nPlease send your link.",
#         reply_markup=ReplyKeyboardRemove(),
#     )


# async def receive_link(update, context):
#     url = update.message.text.strip()
#     parsed_url = urlparse(url)
#     valid_domains = {"youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com"}

#     if (
#         parsed_url.scheme not in ("http", "https")
#         or parsed_url.hostname not in valid_domains
#     ):
#         await update.message.reply_text(
#             "Invalid YouTube Link!❌\nPlease send a valid YouTube link."
#         )
#         return

#     context.user_data["url"] = url
#     context.user_data["state"] = "waiting_for_type"

#     await update.message.reply_text(
#         "Link Recieved!✅\nDo you want to download video or audio?",
#         reply_markup=download_type_keyboard(),
#     )


# async def choose_type(update, context):
#     choice = update.message.text.strip()

#     if choice == "VIDEO🎬":
#         download_type = "video"
#     elif choice == "AUDIO🎵":
#         download_type = "audio"
#     else:
#         return

#     url = context.user_data.get("url")
#     if not url:
#         context.user_data["state"] = "waiting_for_link"
#         await update.message.reply_text("Please send your YouTube link first.")
#         return

#     context.user_data["download_type"] = download_type
#     context.user_data["state"] = "choosing_quality"
#     await update.message.reply_text("Fetching info & qualities...⏳")

#     result = await asyncio.to_thread(procces_youtube, url, download_type)

#     if not result.get("success"):
#         error_msg = result.get("error") or "Could not process this link.❌"
#         await update.message.reply_text(f"Could not process this link.❌\n{error_msg}")
#         return

#     title = result.get("title") or "Unknown Title"
#     duration = result.get("duration") or 0
#     dtype = result.get("download_type") or download_type
#     thumbnail = result.get("thumbnail")
#     qualities = result.get("available_qualities")

#     caption = (
#         f"Title: {title}\n"
#         f"Duration: {duration} sec\n"
#         f"Type: {dtype}\n\n"
#         "Select quality:"
#     )
#     markup = (
#         audio_quality_keyboard()
#         if dtype == "audio"
#         else video_quality_keyboard(qualities)
#     )

#     if thumbnail:
#         await update.message.reply_photo(
#             photo=thumbnail, caption=caption, reply_markup=markup
#         )
#     else:
#         await update.message.reply_text(caption, reply_markup=markup)


# async def handle_quality_callback(update, context):
#     query = update.callback_query
#     if not query or not query.data:
#         return

#     await query.answer()
#     parts = query.data.split(":", 2)
#     if len(parts) != 3 or parts[0] != "q":
#         return

#     _, download_type, quality = parts
#     url = context.user_data.get("url")
#     if not url:
#         await query.message.reply_text("Session expired. Please send /start again.")
#         return

#     context.user_data["state"] = "downloading"
#     await query.message.reply_text(f"Downloading ({quality})...⏳")

#     dl_result = await asyncio.to_thread(
#         download_youtube_media, url, download_type, quality
#     )

#     if not dl_result.get("success"):
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text(
#             f"Download failed ❌\n{dl_result.get('error', 'Unknown error')}"
#         )
#         return

#     file_path = Path(dl_result["file_path"])
#     if not file_path.exists():
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text("Downloaded file not found on disk.❌")
#         return

#     try:
#         with open(file_path, "rb") as f:
#             if download_type == "audio":
#                 await query.message.reply_audio(audio=f, title=dl_result.get("title"))
#             else:
#                 await query.message.reply_video(video=f, caption=dl_result.get("title"))
#         context.user_data["state"] = "waiting_for_link"
#     finally:
#         if file_path.exists():
#             file_path.unlink(missing_ok=True)


# async def handle_message(update, context):
#     if not update.message or not update.message.text:
#         return

#     state = context.user_data.get("state")

#     if state == "waiting_for_link":
#         await receive_link(update, context)
#     elif state in ("waiting_for_type", "choosing_quality", "ready_to_process"):
#         await choose_type(update, context)
#     elif state == "downloading":
#         await update.message.reply_text(
#             "A download is already in progress. Please wait...⏳"
#         )
#     else:
#         await update.message.reply_text("Please send /start to begin.")


# import asyncio
# from pathlib import Path
# from urllib.parse import urlparse
# from telegram import ReplyKeyboardRemove
# from bot.keyboards import (
#     audio_quality_keyboard,
#     download_type_keyboard,
#     video_quality_keyboard,
# )
# from services.youtube import download_youtube_media, procces_youtube

# MAX_TELEGRAM_FILE_SIZE = 50 * 1024 * 1024  # 50 MB


# async def start(update, context):
#     context.user_data.clear()
#     context.user_data["state"] = "waiting_for_link"

#     await update.message.reply_text(
#         "Hello! Welcome to YOUTUBE DOWNLOADER.\nPlease send your link.",
#         reply_markup=ReplyKeyboardRemove(),
#     )


# async def receive_link(update, context):
#     url = update.message.text.strip()
#     parsed_url = urlparse(url)
#     valid_domains = {"youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com"}

#     if (
#         parsed_url.scheme not in ("http", "https")
#         or parsed_url.hostname not in valid_domains
#     ):
#         await update.message.reply_text(
#             "Invalid YouTube Link!❌\nPlease send a valid YouTube link."
#         )
#         return

#     context.user_data["url"] = url
#     context.user_data["state"] = "waiting_for_type"

#     await update.message.reply_text(
#         "Link Recieved!✅\nDo you want to download video or audio?",
#         reply_markup=download_type_keyboard(),
#     )


# async def choose_type(update, context):
#     choice = update.message.text.strip()

#     if choice == "VIDEO🎬":
#         download_type = "video"
#     elif choice == "AUDIO🎵":
#         download_type = "audio"
#     else:
#         return

#     url = context.user_data.get("url")
#     if not url:
#         context.user_data["state"] = "waiting_for_link"
#         await update.message.reply_text("Please send your YouTube link first.")
#         return

#     context.user_data["download_type"] = download_type
#     context.user_data["state"] = "choosing_quality"
#     await update.message.reply_text("Fetching info & qualities...⏳")

#     result = await asyncio.to_thread(procces_youtube, url, download_type)

#     if not result.get("success"):
#         error_msg = result.get("error") or "Could not process this link.❌"
#         await update.message.reply_text(f"Could not process this link.❌\n{error_msg}")
#         return

#     title = result.get("title") or "Unknown Title"
#     duration = result.get("duration") or 0
#     dtype = result.get("download_type") or download_type
#     thumbnail = result.get("thumbnail")
#     qualities = result.get("available_qualities")

#     caption = (
#         f"Title: {title}\n"
#         f"Duration: {duration} sec\n"
#         f"Type: {dtype}\n\n"
#         "Select quality:"
#     )
#     markup = (
#         audio_quality_keyboard()
#         if dtype == "audio"
#         else video_quality_keyboard(qualities)
#     )

#     if thumbnail:
#         await update.message.reply_photo(
#             photo=thumbnail, caption=caption, reply_markup=markup
#         )
#     else:
#         await update.message.reply_text(caption, reply_markup=markup)


# async def handle_quality_callback(update, context):
#     query = update.callback_query
#     if not query or not query.data:
#         return

#     await query.answer()
#     parts = query.data.split(":", 2)
#     if len(parts) != 3 or parts[0] != "q":
#         await query.message.reply_text("Invalid quality selection.")
#         return

#     _, download_type, quality = parts
#     url = context.user_data.get("url")
#     if not url:
#         await query.message.reply_text(
#             "Link not found in session. Please send the YouTube link again."
#         )
#         return

#     context.user_data["state"] = "downloading"
#     await query.message.reply_text(f"Downloading ({quality})...⏳")

#     dl_result = await asyncio.to_thread(
#         download_youtube_media, url, download_type, quality
#     )

#     if not dl_result.get("success"):
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text(
#             f"Download failed ❌\n{dl_result.get('error', 'Unknown error')}"
#         )
#         return

#     file_path = Path(dl_result["file_path"])
#     if not file_path.exists():
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text("Downloaded file not found on disk.❌")
#         return

#     file_size = file_path.stat().st_size
#     if file_size > MAX_TELEGRAM_FILE_SIZE:
#         file_path.unlink(missing_ok=True)
#         context.user_data["state"] = "choosing_quality"
#         size_mb = file_size / (1024 * 1024)
#         await query.message.reply_text(
#             f"File is too large ({size_mb:.1f} MB). Telegram bot upload limit is 50 MB.❌\nPlease choose a lower quality."
#         )
#         return

#     title = dl_result.get("title") or "Downloaded Media"

#     try:
#         sent = False
#         for attempt in range(3):
#             try:
#                 with open(file_path, "rb") as f:
#                     if download_type == "audio":
#                         await query.message.reply_audio(
#                             audio=f,
#                             title=title,
#                             connect_timeout=60,
#                             read_timeout=300,
#                             write_timeout=300,
#                         )
#                     else:
#                         await query.message.reply_video(
#                             video=f,
#                             caption=title,
#                             supports_streaming=True,
#                             connect_timeout=60,
#                             read_timeout=300,
#                             write_timeout=300,
#                         )
#                 sent = True
#                 break
#             except Exception:
#                 if attempt < 2:
#                     await asyncio.sleep(3)

#         if not sent:
#             with open(file_path, "rb") as f:
#                 await query.message.reply_document(
#                     document=f,
#                     caption=title,
#                     connect_timeout=60,
#                     read_timeout=300,
#                     write_timeout=300,
#                 )
#             sent = True

#         if sent:
#             context.user_data["state"] = "waiting_for_link"
#     except Exception as e:
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text(f"Could not send file to user ❌\n{e}")
#     finally:
#         if file_path.exists():
#             file_path.unlink(missing_ok=True)


# async def handle_message(update, context):
#     if not update.message or not update.message.text:
#         return

#     state = context.user_data.get("state")

#     if state == "waiting_for_link":
#         await receive_link(update, context)
#     elif state in ("waiting_for_type", "choosing_quality", "ready_to_process"):
#         await choose_type(update, context)
#     elif state == "downloading":
#         await update.message.reply_text(
#             "A download is already in progress. Please wait...⏳"
#         )
#     else:
#         await update.message.reply_text("Please send /start to begin.")


# import asyncio
# from pathlib import Path
# from urllib.parse import urlparse
# from telegram import ReplyKeyboardRemove
# from bot.keyboards import (
#     audio_quality_keyboard,
#     download_type_keyboard,
#     video_quality_keyboard,
# )
# from services.youtube import download_youtube_media, procces_youtube

# MAX_TELEGRAM_FILE_SIZE = 50 * 1024 * 1024  # 50 MB


# async def start(update, context):
#     context.user_data.clear()
#     context.user_data["state"] = "waiting_for_link"

#     await update.message.reply_text(
#         "Hello! Welcome to YOUTUBE DOWNLOADER.\nPlease send your link.",
#         reply_markup=ReplyKeyboardRemove(),
#     )


# async def receive_link(update, context):
#     url = update.message.text.strip()
#     parsed_url = urlparse(url)
#     valid_domains = {"youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com"}

#     if (
#         parsed_url.scheme not in ("http", "https")
#         or parsed_url.hostname not in valid_domains
#     ):
#         await update.message.reply_text(
#             "Invalid YouTube Link!❌\nPlease send a valid YouTube link."
#         )
#         return

#     context.user_data["url"] = url
#     context.user_data["state"] = "waiting_for_type"

#     await update.message.reply_text(
#         "Link Recieved!✅\nDo you want to download video or audio?",
#         reply_markup=download_type_keyboard(),
#     )


# async def choose_type(update, context):
#     choice = update.message.text.strip()

#     if choice == "VIDEO🎬":
#         download_type = "video"
#     elif choice == "AUDIO🎵":
#         download_type = "audio"
#     else:
#         return

#     url = context.user_data.get("url")
#     if not url:
#         context.user_data["state"] = "waiting_for_link"
#         await update.message.reply_text("Please send your YouTube link first.")
#         return

#     context.user_data["download_type"] = download_type
#     context.user_data["state"] = "choosing_quality"
#     await update.message.reply_text("Fetching info & qualities...⏳")

#     result = await asyncio.to_thread(procces_youtube, url, download_type)

#     if not result.get("success"):
#         error_msg = result.get("error") or "Could not process this link.❌"
#         await update.message.reply_text(f"Could not process this link.❌\n{error_msg}")
#         return

#     title = result.get("title") or "Unknown Title"
#     duration = result.get("duration") or 0
#     dtype = result.get("download_type") or download_type
#     thumbnail = result.get("thumbnail")
#     qualities = result.get("available_qualities")

#     caption = (
#         f"Title: {title}\n"
#         f"Duration: {duration} sec\n"
#         f"Type: {dtype}\n\n"
#         "Select quality:"
#     )
#     markup = (
#         audio_quality_keyboard()
#         if dtype == "audio"
#         else video_quality_keyboard(qualities)
#     )

#     if thumbnail:
#         await update.message.reply_photo(
#             photo=thumbnail, caption=caption, reply_markup=markup
#         )
#     else:
#         await update.message.reply_text(caption, reply_markup=markup)


# async def handle_quality_callback(update, context):
#     query = update.callback_query
#     if not query or not query.data:
#         return

#     await query.answer()
#     parts = query.data.split(":", 2)
#     if len(parts) != 3 or parts[0] != "q":
#         await query.message.reply_text("Invalid quality selection.")
#         return

#     _, download_type, quality = parts
#     url = context.user_data.get("url")
#     if not url:
#         await query.message.reply_text(
#             "Link not found in session. Please send the YouTube link again."
#         )
#         return

#     context.user_data["state"] = "downloading"
#     await query.message.reply_text(f"Downloading ({quality})...⏳")

#     dl_result = await asyncio.to_thread(
#         download_youtube_media, url, download_type, quality
#     )

#     if not dl_result.get("success"):
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text(
#             f"Download failed ❌\n{dl_result.get('error', 'Unknown error')}"
#         )
#         return

#     file_path = Path(dl_result["file_path"])
#     if not file_path.exists():
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text("Downloaded file not found on disk.❌")
#         return

#     file_size = file_path.stat().st_size
#     if file_size > MAX_TELEGRAM_FILE_SIZE:
#         file_path.unlink(missing_ok=True)
#         context.user_data["state"] = "choosing_quality"
#         size_mb = file_size / (1024 * 1024)
#         await query.message.reply_text(
#             f"File is too large ({size_mb:.1f} MB). Telegram bot upload limit is 50 MB.❌\nPlease choose a lower quality."
#         )
#         return

#     title = dl_result.get("title") or "Downloaded Media"

#     try:
#         sent = False
#         for attempt in range(3):
#             try:
#                 with open(file_path, "rb") as f:
#                     if download_type == "audio":
#                         await query.message.reply_audio(
#                             audio=f,
#                             title=title,
#                             connect_timeout=60,
#                             read_timeout=300,
#                             write_timeout=300,
#                         )
#                     else:
#                         await query.message.reply_video(
#                             video=f,
#                             caption=title,
#                             supports_streaming=True,
#                             connect_timeout=60,
#                             read_timeout=300,
#                             write_timeout=300,
#                         )
#                 sent = True
#                 break
#             except Exception:
#                 if attempt < 2:
#                     await asyncio.sleep(3)

#         if not sent:
#             with open(file_path, "rb") as f:
#                 await query.message.reply_document(
#                     document=f,
#                     caption=title,
#                     connect_timeout=60,
#                     read_timeout=300,
#                     write_timeout=300,
#                 )
#             sent = True

#         if sent:
#             context.user_data["state"] = "waiting_for_link"
#     except Exception as e:
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text(f"Could not send file to user ❌\n{e}")
#     finally:
#         if file_path.exists():
#             file_path.unlink(missing_ok=True)


# async def handle_message(update, context):
#     if not update.message or not update.message.text:
#         return

#     state = context.user_data.get("state")

#     if state == "waiting_for_link":
#         await receive_link(update, context)
#     elif state in ("waiting_for_type", "choosing_quality", "ready_to_process"):
#         await choose_type(update, context)
#     elif state == "downloading":
#         await update.message.reply_text(
#             "A download is already in progress. Please wait...⏳"
#         )
#     else:
#         await update.message.reply_text("Please send /start to begin.")


# import asyncio
# import logging
# from pathlib import Path
# from urllib.parse import urlparse
# from telegram import ReplyKeyboardRemove
# from bot.keyboards import (
#     audio_quality_keyboard,
#     download_type_keyboard,
#     video_quality_keyboard,
# )
# from services.youtube import download_youtube_media, procces_youtube


# async def start(update, context):
#     context.user_data.clear()
#     context.user_data["state"] = "waiting_for_link"

#     await update.message.reply_text(
#         "Hello! Welcome to YOUTUBE DOWNLOADER.\nPlease send your link.",
#         reply_markup=ReplyKeyboardRemove(),
#     )


# async def receive_link(update, context):
#     url = update.message.text.strip()
#     parsed_url = urlparse(url)
#     valid_domains = {"youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com"}

#     if (
#         parsed_url.scheme not in ("http", "https")
#         or parsed_url.hostname not in valid_domains
#     ):
#         await update.message.reply_text(
#             "Invalid YouTube Link!❌\nPlease send a valid YouTube link."
#         )
#         return

#     context.user_data["url"] = url
#     context.user_data["state"] = "waiting_for_type"

#     await update.message.reply_text(
#         "Link Recieved!✅\nDo you want to download video or audio?",
#         reply_markup=download_type_keyboard(),
#     )


# async def choose_type(update, context):
#     choice = update.message.text.strip()

#     if choice == "VIDEO🎬":
#         download_type = "video"
#     elif choice == "AUDIO🎵":
#         download_type = "audio"
#     else:
#         return

#     url = context.user_data.get("url")
#     if not url:
#         context.user_data["state"] = "waiting_for_link"
#         await update.message.reply_text("Please send your YouTube link first.")
#         return

#     context.user_data["download_type"] = download_type
#     context.user_data["state"] = "choosing_quality"
#     await update.message.reply_text("Fetching info & qualities...⏳")

#     result = await asyncio.to_thread(procces_youtube, url, download_type)

#     if not result.get("success"):
#         error_msg = result.get("error") or "Could not process this link.❌"
#         await update.message.reply_text(f"Could not process this link.❌\n{error_msg}")
#         return

#     title = result.get("title") or "Unknown Title"
#     duration = result.get("duration") or 0
#     dtype = result.get("download_type") or download_type
#     thumbnail = result.get("thumbnail")
#     qualities = result.get("available_qualities")

#     caption = (
#         f"Title: {title}\n"
#         f"Duration: {duration} sec\n"
#         f"Type: {dtype}\n\n"
#         "Select quality:"
#     )
#     markup = (
#         audio_quality_keyboard()
#         if dtype == "audio"
#         else video_quality_keyboard(qualities)
#     )

#     if thumbnail:
#         await update.message.reply_photo(
#             photo=thumbnail, caption=caption, reply_markup=markup
#         )
#     else:
#         await update.message.reply_text(caption, reply_markup=markup)


# async def _send_media(message, file_path: Path, download_type: str, dl_result: dict):
#     title = dl_result.get("title") or "Downloaded Media"
#     duration = dl_result.get("duration")
#     width = dl_result.get("width")
#     height = dl_result.get("height")
#     thumb_path = dl_result.get("thumbnail_path")

#     thumb_file = None
#     if thumb_path and Path(thumb_path).exists():
#         thumb_file = open(thumb_path, "rb")

#     try:
#         for attempt in range(2):
#             try:
#                 if thumb_file:
#                     thumb_file.seek(0)
#                 with open(file_path, "rb") as f:
#                     if download_type == "audio":
#                         await message.reply_audio(
#                             audio=f,
#                             title=title,
#                             duration=int(duration) if duration else None,
#                             thumbnail=thumb_file,
#                             connect_timeout=60,
#                             read_timeout=300,
#                             write_timeout=300,
#                         )
#                     else:
#                         await message.reply_video(
#                             video=f,
#                             caption=title,
#                             duration=int(duration) if duration else None,
#                             width=int(width) if width else None,
#                             height=int(height) if height else None,
#                             thumbnail=thumb_file,
#                             supports_streaming=True,
#                             connect_timeout=60,
#                             read_timeout=300,
#                             write_timeout=300,
#                         )
#                 return
#             except Exception as exc:
#                 logging.warning("Media send attempt %s failed: %s", attempt + 1, exc)
#                 if attempt == 0:
#                     await asyncio.sleep(2)

#         if thumb_file:
#             thumb_file.seek(0)
#         with open(file_path, "rb") as doc_file:
#             await message.reply_document(
#                 document=doc_file,
#                 caption=title,
#                 thumbnail=thumb_file,
#                 connect_timeout=60,
#                 read_timeout=300,
#                 write_timeout=300,
#             )
#     finally:
#         if thumb_file:
#             thumb_file.close()


# async def handle_quality_callback(update, context):
#     query = update.callback_query
#     if not query or not query.data:
#         return

#     await query.answer()
#     parts = query.data.split(":", 2)
#     if len(parts) != 3 or parts[0] != "q":
#         await query.message.reply_text("Invalid quality selection.")
#         return

#     _, download_type, quality = parts
#     url = context.user_data.get("url")
#     if not url:
#         await query.message.reply_text(
#             "Link not found in session. Please send the YouTube link again."
#         )
#         return

#     context.user_data["state"] = "downloading"
#     await query.message.reply_text(f"Downloading ({quality})...⏳")

#     dl_result = await asyncio.to_thread(
#         download_youtube_media, url, download_type, quality
#     )

#     if not dl_result.get("success"):
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text(
#             f"Download failed ❌\n{dl_result.get('error', 'Unknown error')}"
#         )
#         return

#     file_path = Path(dl_result["file_path"])
#     thumb_path = dl_result.get("thumbnail_path")

#     if not file_path.exists():
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text("Downloaded file not found on disk.❌")
#         return

#     try:
#         await _send_media(query.message, file_path, download_type, dl_result)
#         context.user_data["state"] = "waiting_for_link"
#     except Exception as e:
#         logging.exception("Failed to send file to Telegram")
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text(f"Could not send file to user ❌\n{e}")
#     finally:
#         if file_path.exists():
#             file_path.unlink(missing_ok=True)
#         if thumb_path:
#             Path(thumb_path).unlink(missing_ok=True)


# async def handle_message(update, context):
#     if not update.message or not update.message.text:
#         return

#     state = context.user_data.get("state")

#     if state == "waiting_for_link":
#         await receive_link(update, context)
#     elif state in ("waiting_for_type", "choosing_quality", "ready_to_process"):
#         await choose_type(update, context)
#     elif state == "downloading":
#         await update.message.reply_text(
#             "A download is already in progress. Please wait...⏳"
#         )
#     else:
#         await update.message.reply_text("Please send /start to begin.")


# import asyncio
# import logging
# from pathlib import Path
# from urllib.parse import urlparse
# from telegram import ReplyKeyboardRemove, LinkPreviewOptions
# from bot.keyboards import (
#     audio_quality_keyboard,
#     download_type_keyboard,
#     video_quality_keyboard,
# )
# from services.youtube import (
#     UNAVAILABLE_MSG,
#     download_youtube_media,
#     procces_youtube,
# )


# def _format_duration(seconds: int | float | None) -> str:
#     if not seconds:
#         return "00:00"
#     total_sec = int(seconds)
#     hours, rem = divmod(total_sec, 3600)
#     minutes, secs = divmod(rem, 60)
#     if hours > 0:
#         return f"{hours:02d}:{minutes:02d}:{secs:02d}"
#     return f"{minutes:02d}:{secs:02d}"


# def _is_youtube_url(text: str) -> bool:
#     parsed_url = urlparse(text.strip())
#     valid_domains = {"youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com"}
#     return (
#         parsed_url.scheme in ("http", "https") and parsed_url.hostname in valid_domains
#     )


# async def start(update, context):
#     context.user_data.clear()
#     context.user_data["state"] = "waiting_for_link"

#     await update.message.reply_text(
#         "Hello! Welcome to YOUTUBE DOWNLOADER.\nPlease send your link.",
#         reply_markup=ReplyKeyboardRemove(),
#     )


# async def receive_link(update, context):
#     url = update.message.text.strip()

#     if not _is_youtube_url(url):
#         await update.message.reply_text(
#             "Invalid YouTube Link!❌\nPlease send a valid YouTube link."
#         )
#         return

#     context.user_data["url"] = url
#     context.user_data["state"] = "waiting_for_type"

#     await update.message.reply_text(
#         "Link Recieved!✅\nDo you want to download video or audio?",
#         reply_markup=download_type_keyboard(),
#     )


# async def choose_type(update, context):
#     choice = update.message.text.strip()

#     if choice == "VIDEO🎬":
#         download_type = "video"
#     elif choice == "AUDIO🎵":
#         download_type = "audio"
#     else:
#         return

#     url = context.user_data.get("url")
#     if not url:
#         context.user_data["state"] = "waiting_for_link"
#         await update.message.reply_text("Please send your YouTube link first.⚠")
#         return

#     context.user_data["download_type"] = download_type
#     context.user_data["state"] = "choosing_quality"
#     await update.message.reply_text("Fetching info & qualities...⏳")

#     result = await asyncio.to_thread(procces_youtube, url, download_type)

#     if not result.get("success"):
#         error_msg = result.get("error") or UNAVAILABLE_MSG
#         await update.message.reply_text(
#             f"{error_msg} ❌",
#             link_preview_options=LinkPreviewOptions(is_disabled=True),
#         )
#         return

#     title = result.get("title") or "Unknown Title"
#     duration = result.get("duration") or 0
#     dtype = result.get("download_type") or download_type
#     thumbnail = result.get("thumbnail")
#     qualities = result.get("available_qualities")

#     caption = (
#         f"Title: {title}\n"
#         f"Duration: {_format_duration(duration)}\n"
#         f"Type: {dtype}\n\n"
#         "Select quality:"
#     )
#     markup = (
#         audio_quality_keyboard()
#         if dtype == "audio"
#         else video_quality_keyboard(qualities)
#     )

#     if thumbnail:
#         await update.message.reply_photo(
#             photo=thumbnail, caption=caption, reply_markup=markup
#         )
#     else:
#         await update.message.reply_text(caption, reply_markup=markup)


# async def _send_media(message, file_path: Path, download_type: str, dl_result: dict):
#     title = dl_result.get("title") or "Downloaded Media"
#     duration = dl_result.get("duration")
#     width = dl_result.get("width")
#     height = dl_result.get("height")
#     thumb_path = dl_result.get("thumbnail_path")

#     thumb_file = None
#     if thumb_path and Path(thumb_path).exists():
#         thumb_file = open(thumb_path, "rb")

#     try:
#         for attempt in range(2):
#             try:
#                 if thumb_file:
#                     thumb_file.seek(0)
#                 with open(file_path, "rb") as f:
#                     if download_type == "audio":
#                         await message.reply_audio(
#                             audio=f,
#                             title=title,
#                             duration=int(duration) if duration else None,
#                             thumbnail=thumb_file,
#                             connect_timeout=60,
#                             read_timeout=300,
#                             write_timeout=300,
#                         )
#                     else:
#                         await message.reply_video(
#                             video=f,
#                             caption=title,
#                             duration=int(duration) if duration else None,
#                             width=int(width) if width else None,
#                             height=int(height) if height else None,
#                             thumbnail=thumb_file,
#                             supports_streaming=True,
#                             connect_timeout=60,
#                             read_timeout=300,
#                             write_timeout=300,
#                         )
#                 return
#             except Exception as exc:
#                 logging.warning("Media send attempt %s failed: %s", attempt + 1, exc)
#                 if attempt == 0:
#                     await asyncio.sleep(2)

#         if thumb_file:
#             thumb_file.seek(0)
#         with open(file_path, "rb") as doc_file:
#             await message.reply_document(
#                 document=doc_file,
#                 caption=title,
#                 thumbnail=thumb_file,
#                 connect_timeout=60,
#                 read_timeout=300,
#                 write_timeout=300,
#             )
#     finally:
#         if thumb_file:
#             thumb_file.close()


# async def handle_quality_callback(update, context):
#     query = update.callback_query
#     if not query or not query.data:
#         return

#     await query.answer()
#     parts = query.data.split(":", 2)
#     if len(parts) != 3 or parts[0] != "q":
#         await query.message.reply_text("Invalid quality selection.")
#         return

#     _, download_type, quality = parts
#     url = context.user_data.get("url")
#     if not url:
#         await query.message.reply_text(
#             "Link not found in session. Please send the YouTube link again."
#         )
#         return

#     context.user_data["state"] = "downloading"
#     await query.message.reply_text(f"Downloading ({quality})...⏳")

#     dl_result = await asyncio.to_thread(
#         download_youtube_media, url, download_type, quality
#     )

#     if not dl_result.get("success"):
#         context.user_data["state"] = "choosing_quality"
#         error_msg = dl_result.get("error") or UNAVAILABLE_MSG
#         await query.message.reply_text(f"{error_msg} ❌")
#         return

#     file_path = Path(dl_result["file_path"])
#     thumb_path = dl_result.get("thumbnail_path")

#     if not file_path.exists():
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text("Downloaded file not found on disk.❌")
#         return

#     try:
#         await _send_media(query.message, file_path, download_type, dl_result)
#         context.user_data["state"] = "waiting_for_link"
#     except Exception as e:
#         logging.exception("Failed to send file to Telegram")
#         context.user_data["state"] = "choosing_quality"
#         await query.message.reply_text(
#             f"{UNAVAILABLE_MSG} ❌",
#             link_preview_options=LinkPreviewOptions(is_disabled=True),
#         )
#     finally:
#         if file_path.exists():
#             file_path.unlink(missing_ok=True)
#         if thumb_path:
#             Path(thumb_path).unlink(missing_ok=True)


# async def handle_message(update, context):
#     if not update.message or not update.message.text:
#         return

#     text = update.message.text.strip()
#     state = context.user_data.get("state")

#     if state == "downloading":
#         await update.message.reply_text(
#             "A download is already in progress. Please wait...⏳"
#         )
#         return

#     if _is_youtube_url(text):
#         await receive_link(update, context)
#         return

#     if state == "waiting_for_link":
#         await receive_link(update, context)
#     elif state in ("waiting_for_type", "choosing_quality", "ready_to_process"):
#         await choose_type(update, context)
#     else:
#         await update.message.reply_text("Please send /start to begin.")


import asyncio
import logging
from pathlib import Path
import shutil
from urllib.parse import urlparse
from telegram import LinkPreviewOptions, ReplyKeyboardRemove
from bot.keyboards import (
    audio_quality_keyboard,
    download_type_keyboard,
    video_quality_keyboard,
)
from services.youtube import (
    UNAVAILABLE_MSG,
    download_youtube_media,
    procces_youtube,
)


def _format_duration(seconds: int | float | None) -> str:
    if not seconds:
        return "00:00"
    total_sec = int(seconds)
    hours, rem = divmod(total_sec, 3600)
    minutes, secs = divmod(rem, 60)
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def _is_youtube_url(text: str) -> bool:
    parsed_url = urlparse(text.strip())
    valid_domains = {"youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com"}
    return (
        parsed_url.scheme in ("http", "https") and parsed_url.hostname in valid_domains
    )


def _cleanup_path(target: str | Path | None) -> None:
    if not target:
        return
    p = Path(target)
    if not p.exists():
        return
    if p.is_file():
        parent_dir = p.parent
        p.unlink(missing_ok=True)
        if parent_dir.name.startswith(("yt_bot_", "yt_local_")) and parent_dir.exists():
            shutil.rmtree(parent_dir, ignore_errors=True)
    elif p.is_dir():
        shutil.rmtree(p, ignore_errors=True)


async def start(update, context):
    context.user_data.clear()
    context.user_data["state"] = "waiting_for_link"

    await update.message.reply_text(
        "Hello! Welcome to YOUTUBE DOWNLOADER.\nPlease send your link.",
        reply_markup=ReplyKeyboardRemove(),
    )


async def receive_link(update, context):
    url = update.message.text.strip()

    if not _is_youtube_url(url):
        await update.message.reply_text(
            "Invalid YouTube Link!❌\nPlease send a valid YouTube link."
        )
        return

    context.user_data["url"] = url
    context.user_data["state"] = "waiting_for_type"

    await update.message.reply_text(
        "Link Recieved!✅\nDo you want to download video or audio?",
        reply_markup=download_type_keyboard(),
    )


async def choose_type(update, context):
    choice = update.message.text.strip()

    if choice == "VIDEO🎬":
        download_type = "video"
    elif choice == "AUDIO🎵":
        download_type = "audio"
    else:
        return

    url = context.user_data.get("url")
    if not url:
        context.user_data["state"] = "waiting_for_link"
        await update.message.reply_text("Please send your YouTube link first.⚠")
        return

    context.user_data["download_type"] = download_type
    context.user_data["state"] = "choosing_quality"
    await update.message.reply_text("Fetching info & qualities...⏳")

    result = await procces_youtube(url, download_type)

    if not isinstance(result, dict) or not result.get("success"):
        error_msg = (
            result.get("error") if isinstance(result, dict) else None
        ) or UNAVAILABLE_MSG
        await update.message.reply_text(
            f"{error_msg} ❌",
            link_preview_options=LinkPreviewOptions(is_disabled=True),
        )
        return

    title = result.get("title") or "Unknown Title"
    duration = result.get("duration") or 0
    dtype = result.get("download_type") or download_type
    thumbnail = result.get("thumbnail")
    qualities = result.get("available_qualities")

    caption = (
        f"Title: {title}\n"
        f"Duration: {_format_duration(duration)}\n"
        f"Type: {dtype}\n\n"
        "Select quality:"
    )
    markup = (
        audio_quality_keyboard()
        if dtype == "audio"
        else video_quality_keyboard(qualities)
    )

    if thumbnail:
        await update.message.reply_photo(
            photo=thumbnail, caption=caption, reply_markup=markup
        )
    else:
        await update.message.reply_text(caption, reply_markup=markup)


async def _send_media(message, file_path: Path, download_type: str, dl_result: dict):
    title = dl_result.get("title") or "Downloaded Media"
    duration = dl_result.get("duration")
    width = dl_result.get("width")
    height = dl_result.get("height")
    thumb_path = dl_result.get("thumbnail_path")

    thumb_file = None
    if thumb_path and Path(thumb_path).exists():
        thumb_file = open(thumb_path, "rb")

    try:
        for attempt in range(2):
            try:
                if thumb_file:
                    thumb_file.seek(0)
                with open(file_path, "rb") as f:
                    if download_type == "audio":
                        await message.reply_audio(
                            audio=f,
                            title=title,
                            duration=int(duration) if duration else None,
                            thumbnail=thumb_file,
                            connect_timeout=60,
                            read_timeout=300,
                            write_timeout=300,
                        )
                    else:
                        await message.reply_video(
                            video=f,
                            caption=title,
                            duration=int(duration) if duration else None,
                            width=int(width) if width else None,
                            height=int(height) if height else None,
                            thumbnail=thumb_file,
                            supports_streaming=True,
                            connect_timeout=60,
                            read_timeout=300,
                            write_timeout=300,
                        )
                return
            except Exception as exc:
                logging.warning("Media send attempt %s failed: %s", attempt + 1, exc)
                if attempt == 0:
                    await asyncio.sleep(2)

        if thumb_file:
            thumb_file.seek(0)
        with open(file_path, "rb") as doc_file:
            await message.reply_document(
                document=doc_file,
                caption=title,
                thumbnail=thumb_file,
                connect_timeout=60,
                read_timeout=300,
                write_timeout=300,
            )
    finally:
        if thumb_file:
            thumb_file.close()


async def handle_quality_callback(update, context):
    query = update.callback_query
    if not query or not query.data:
        return

    await query.answer()
    parts = query.data.split(":", 2)
    if len(parts) != 3 or parts[0] != "q":
        await query.message.reply_text("Invalid quality selection.")
        return

    _, download_type, quality = parts
    url = context.user_data.get("url")
    if not url:
        await query.message.reply_text(
            "Link not found in session. Please send the YouTube link again."
        )
        return

    context.user_data["state"] = "downloading"
    await query.message.reply_text(f"Downloading ({quality})...⏳")

    dl_result = await download_youtube_media(url, download_type, quality)

    if isinstance(dl_result, Path):
        dl_result = {"success": True, "file_path": str(dl_result)}

    if not isinstance(dl_result, dict) or not dl_result.get("success"):
        context.user_data["state"] = "choosing_quality"
        error_msg = (
            dl_result.get("error") if isinstance(dl_result, dict) else None
        ) or UNAVAILABLE_MSG
        await query.message.reply_text(f"{error_msg} ❌")
        return

    raw_file_path = dl_result.get("file_path")
    file_path = Path(raw_file_path) if raw_file_path else None
    thumb_path = dl_result.get("thumbnail_path")

    if not file_path or not file_path.exists():
        context.user_data["state"] = "choosing_quality"
        await query.message.reply_text("Downloaded file not found on disk.❌")
        return

    try:
        await _send_media(query.message, file_path, download_type, dl_result)
        context.user_data["state"] = "waiting_for_link"
    except Exception:
        logging.exception("Failed to send file to Telegram")
        context.user_data["state"] = "choosing_quality"
        await query.message.reply_text(
            f"{UNAVAILABLE_MSG} ❌",
            link_preview_options=LinkPreviewOptions(is_disabled=True),
        )
    finally:
        _cleanup_path(file_path)
        _cleanup_path(thumb_path)


async def handle_message(update, context):
    if not update.message or not update.message.text:
        return

    text = update.message.text.strip()
    state = context.user_data.get("state")

    if state == "downloading":
        await update.message.reply_text(
            "A download is already in progress. Please wait...⏳"
        )
        return

    if _is_youtube_url(text):
        await receive_link(update, context)
        return

    if state == "waiting_for_link":
        await receive_link(update, context)
    elif state in ("waiting_for_type", "choosing_quality", "ready_to_process"):
        await choose_type(update, context)
    else:
        await update.message.reply_text("Please send /start to begin.")
