import requests
from aiogram import Router, F, types
from data.config import WEATHER_API

router = Router()

@router.message(F.text == "🌤 Ob-havo")
async def get_weather(message: types.Message):
    city = "Urgench"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&lang=uz&appid={WEATHER_API}"
    try:
        res = requests.get(url).json()
        temp = res['main']['temp']
        desc = res['weather'][0]['description']
        await message.answer(f"📍 {city}: {temp}°C\n☁️ {desc.capitalize()}")
    except:
        await message.answer("Ob-havo ma'lumotlarini olishda xatolik!")