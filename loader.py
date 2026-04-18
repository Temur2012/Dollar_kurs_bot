from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from utils.db.postgres import Database


bot = Bot(token='8562901744:AAGgoLQNx-zZLYLgghhyLAlxKtB8VQi9QYM')
db = Database()

dp = Dispatcher(storage=MemoryStorage())
