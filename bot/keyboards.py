from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)


def download_type_keyboard():
    keyboard = [
        [KeyboardButton(text="VIDEO🎬"), KeyboardButton(text="AUDIO🎵")],
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)


def video_quality_keyboard(qualities: list[str] | None = None) -> InlineKeyboardMarkup:
    options = qualities or ["1080p", "720p", "480p", "360p", "Best"]
    rows = []
    row = []
    for q in options:
        row.append(InlineKeyboardButton(text=q, callback_data=f"q:video:{q}"))
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    return InlineKeyboardMarkup(rows)


def audio_quality_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("320 kbps", callback_data="q:audio:320"),
                InlineKeyboardButton("192 kbps", callback_data="q:audio:192"),
                InlineKeyboardButton("128 kbps", callback_data="q:audio:128"),
            ]
        ]
    )
