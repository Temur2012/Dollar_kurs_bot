from aiogram import Router
from .users import setup_routers as setup_users_routers
from .users import help, start, weather, currency, echo # Barcha modullarni shu yerda import qiling

def setup_routers() -> Router:
    router = Router()
    router.include_router(setup_users_routers())
    return router