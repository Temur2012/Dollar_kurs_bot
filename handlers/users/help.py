from aiogram import types
from aiogram.filters import Command
from loader import dp


@dp.message(Command("help"))
async def help(message: types.Message):
    admin_link = "https://t.me/Temur_Officall1"

    text = (
        f"Assalomu alaykum, {message.from_user.full_name}!\n\n"
        f"🆘 **Yordam bo'limi**\n\n"
        f"Savollar yoki takliflar bo'lsa, adminga murojaat qiling:\n"
        f"👤 Admin: [Temur_Officall1]({admin_link})\n\n"
        f"Mavjud buyruqlar:\n"
        f"/start - Botni ishga tushirish\n"
        f"/weather - Urganch ob-havosi\n"
        f"/currency - Valyuta kurslari"
    )

    await message.answer(text, parse_mode="Markdown", disable_web_page_preview=True)