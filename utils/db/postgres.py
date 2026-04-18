import asyncpg
from data import config

class Database:
    def __init__(self):
        self.pool = None

    async def create(self):
        # Ma'lumotlar bazasiga ulanish hovuzi
        self.pool = await asyncpg.create_pool(
            user=config.DB_USER,
            password=config.DB_PASS,
            host=config.DB_HOST,
            database=config.DB_NAME,
            port=int(config.DB_PORT)
        )

    async def create_table_users(self):
        # Users jadvalini yaratish
        sql = """
        CREATE TABLE IF NOT EXISTS Users (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(255),
            username VARCHAR(255),
            telegram_id BIGINT NOT NULL UNIQUE
        );
        """
        await self.pool.execute(sql)

    async def add_user(self, telegram_id, full_name, username=None):
        # Foydalanuvchini bazaga qo'shish
        sql = "INSERT INTO Users (telegram_id, full_name, username) VALUES ($1, $2, $3) ON CONFLICT (telegram_id) DO NOTHING"
        await self.pool.execute(sql, telegram_id, full_name, username)