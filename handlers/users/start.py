from aiogram import Router, types
from aiogram.filters import CommandStart
from loader import db
from keyboards.reply.main_menu import main_menu

router = Router()

@router.message(CommandStart())
async def start(message: types.Message):
    full_name = message.from_user.full_name
    telegram_id = message.from_user.id
    username = message.from_user.username

    try:
        await db.add_user(telegram_id=telegram_id, full_name=full_name, username=username)
    except Exception as e:
        print(f"Baza xatoligi: {e}")

    await message.answer(f"Salom {full_name}! Botimizga xush kelibsiz.", reply_markup=main_menu)