from aiogram.types import Message
from aiogram_dialog import DialogManager, StartMode

from states.menu_start_state import MainSG
from utils.database import Database


async def handle_start_cmd(message: Message, dialog_manager: DialogManager):
    user_id = message.from_user.id
    username = message.from_user.username
    database = Database()
    database.create_profile(user_id, username)
    await dialog_manager.start(MainSG.start_step, mode=StartMode.RESET_STACK)