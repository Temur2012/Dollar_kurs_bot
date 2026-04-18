import requests
from aiogram import Router, F, types
from data.config import CURRENCY_API

router = Router()

@router.message(F.text == "💵 Dollar kursi")
async def get_currency(message: types.Message):
    url = f"https://v6.exchangerate-api.com/v6/{CURRENCY_API}/pair/USD/UZS"
    try:
        res = requests.get(url).json()
        if res.get('result') == 'success':
            rate = res['conversion_rate']
            await message.answer(f"🇺🇸 1 Dollar = {rate} so'm")
    except:
        await message.answer("Dollar kursini olishda xatolik!")