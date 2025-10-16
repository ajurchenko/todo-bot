from aiogram.types import Message, CallbackQuery
from aiogram_dialog import DialogManager
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Button

from states.menu_start_state import MainSG
from utils.database import Database


async def handle_title_msg(message: Message, _: MessageInput, dialog_manager: DialogManager):
    user_task = message.text
    dialog_manager.dialog_data['title'] = user_task
    await dialog_manager.next()

async def handle_time_msg(message: Message, _: MessageInput, dialog_manager: DialogManager):
    task_time = message.text
    dialog_manager.dialog_data['time'] = task_time
    await dialog_manager.next()

async def handle_reason_msg(message: Message, _: MessageInput, dialog_manager: DialogManager):
    task_reason = message.text
    dialog_manager.dialog_data['reason'] = task_reason
    await dialog_manager.next()

async def handle_confirm_btn(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    user_id = dialog_manager.event.from_user.id
    title = dialog_manager.dialog_data.get('title')
    time = dialog_manager.dialog_data.get('time')
    reason = dialog_manager.dialog_data.get('reason')
    database = Database()
    database.add_task(user_id,title,time,reason)
    await dialog_manager.start(MainSG.start_step)