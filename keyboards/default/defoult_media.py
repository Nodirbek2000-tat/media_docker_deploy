from aiogram.types import KeyboardButton,ReplyKeyboardMarkup


keyboard=ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🎵Musiqa topish"),
            KeyboardButton(text="📹Video topish"),
        ],
        [
            KeyboardButton(text="🏞Rasm topish")
        ],
    ],
    resize_keyboard=True
)