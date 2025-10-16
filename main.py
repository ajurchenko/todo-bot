import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram_dialog import setup_dialogs
from environs import Env

from commands.user_cmd import handle_start_cmd
from dialogs import add_task_dialog
from dialogs.history_dialog import history_dialog
from dialogs.menu_dialog import main_dialog
from dialogs.show_dialog import show_tasks_dialog

env = Env()
env.read_env('.env')
TOKEN = env.str('TOKEN')

async def main():
    storage = MemoryStorage()
    bot = Bot(token=TOKEN)
    dp = Dispatcher(storage=storage)
    dp.message.register(handle_start_cmd, Command('start'))
    dp.include_router(main_dialog)
    dp.include_router(add_task_dialog)
    dp.include_router(show_tasks_dialog)
    dp.include_router(history_dialog)
    setup_dialogs(dp)
    await dp.start_polling(bot, skip_updates=True)


asyncio.run(main())