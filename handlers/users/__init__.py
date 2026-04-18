from aiogram import Router
from . import start, weather, currency

def setup_routers() -> Router:
    router = Router()
    router.include_router(start.router)
    router.include_router(weather.router)
    router.include_router(currency.router)
    return router