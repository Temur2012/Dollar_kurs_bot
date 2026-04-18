import asyncio
import logging
from aiogram import Bot, Dispatcher
from utils.db.postgres import Database
db = Database()
from loader import db, bot, dp
from loader import db, bot


async def database_connected():
    await db.create()
    await db.create_table_users()


async def aiogram_on_startup_polling(dispatcher: Dispatcher, bot: Bot) -> None:
    from handlers import setup_routers
    from utils.set_bot_commands import set_default_commands
    from utils.notify_admins import on_startup_notify

    await database_connected()
    dispatcher.include_router(setup_routers())

    await bot.delete_webhook(drop_pending_updates=True)
    await on_startup_notify(bot=bot)
    await set_default_commands(bot=bot)
    print("Bot ishga tushdi!")


def main():
    dp.startup.register(aiogram_on_startup_polling)
    asyncio.run(dp.start_polling(bot, close_bot_session=True))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()