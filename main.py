# from telegram.ext import Application, CommandHandler, MessageHandler, filters
# from config.settings import bot_token
# from bot.handlers import start, handle_message


# def main():
#     app = (
#         Application.builder()
#         .token(bot_token)
#         .proxy("http://127.0.0.1:10808")
#         .get_updates_proxy("http://127.0.0.1:10808")
#         .build()
#     )

#     app.add_handler(CommandHandler("start", start))

#     app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
#     print("bot is running")
#     app.run_polling()


# if __name__ == "__main__":
#     main()


# import logging
# from telegram.ext import (
#     Application,
#     CallbackQueryHandler,
#     CommandHandler,
#     MessageHandler,
#     filters,
# )
# from bot.handlers import handle_message, handle_quality_callback, start
# from config.settings import bot_token

# logging.basicConfig(
#     format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
#     level=logging.INFO,
# )


# async def error_handler(update, context):
#     logging.error("Exception while handling an update:", exc_info=context.error)


# def main():
#     app = (
#         Application.builder()
#         .token(bot_token)
#         .proxy("http://127.0.0.1:10808")
#         .get_updates_proxy("http://127.0.0.1:10808")
#         .build()
#     )

#     app.add_handler(CommandHandler("start", start))
#     app.add_handler(CallbackQueryHandler(handle_quality_callback, pattern=r"^q:"))
#     app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
#     app.add_error_handler(error_handler)

#     print("bot is running")
#     app.run_polling()


# if __name__ == "__main__":
#     main()


# import logging
# from telegram.ext import (
#     Application,
#     CallbackQueryHandler,
#     CommandHandler,
#     MessageHandler,
#     filters,
# )
# from telegram.request import HTTPXRequest
# from bot.handlers import handle_message, handle_quality_callback, start
# from config.settings import bot_token

# logging.basicConfig(
#     format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
#     level=logging.INFO,
# )


# async def error_handler(update, context):
#     logging.error("Exception while handling an update:", exc_info=context.error)


# def main():
#     request = HTTPXRequest(
#         proxy="http://127.0.0.1:10808",
#         connect_timeout=30.0,
#         read_timeout=180.0,
#         write_timeout=180.0,
#         pool_timeout=30.0,
#     )
#     get_updates_request = HTTPXRequest(
#         proxy="http://127.0.0.1:10808",
#         connect_timeout=30.0,
#         read_timeout=60.0,
#         write_timeout=30.0,
#         pool_timeout=30.0,
#     )

#     app = (
#         Application.builder()
#         .token(bot_token)
#         .request(request)
#         .get_updates_request(get_updates_request)
#         .build()
#     )

#     app.add_handler(CommandHandler("start", start))
#     app.add_handler(CallbackQueryHandler(handle_quality_callback, pattern=r"^q:"))
#     app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
#     app.add_error_handler(error_handler)

#     print("bot is running")
#     app.run_webhook()


# if __name__ == "__main__":
#     main()


import logging
import os
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    MessageHandler,
    filters,
)
from telegram.request import HTTPXRequest
from bot.handlers import handle_message, handle_quality_callback, start
from config.settings import bot_token

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)


async def error_handler(update, context):
    logging.error("Exception while handling an update:", exc_info=context.error)


def main():
    proxy_url = os.getenv("PROXY_URL") or None
    port = int(os.getenv("PORT", "8080"))
    webhook_path = os.getenv("WEBHOOK_PATH", "telegram").strip("/")
    webhook_url = os.getenv("WEBHOOK_URL")

    if not webhook_url:
        raise ValueError(
            "WEBHOOK_URL environment variable is required for webhook mode."
        )

    request = HTTPXRequest(
        proxy=proxy_url,
        connect_timeout=30.0,
        read_timeout=180.0,
        write_timeout=180.0,
        pool_timeout=30.0,
    )

    app = Application.builder().token(bot_token).request(request).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_quality_callback, pattern=r"^q:"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_error_handler(error_handler)

    logging.info("Starting webhook server on port %s with path /%s", port, webhook_path)
    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=webhook_path,
        webhook_url=webhook_url,
    )


if __name__ == "__main__":
    main()
