from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🌤 Ob-havo"),
            KeyboardButton(text="💵 Dollar kursi")
        ]
    ],
    resize_keyboard=True
)