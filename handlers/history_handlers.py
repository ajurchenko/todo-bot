from aiogram.types import CallbackQuery
from aiogram_dialog import DialogManager
from aiogram_dialog.widgets.kbd import Button

from states.history_state import HisSG
from utils.database import Database


async def select_history_btn(callback: CallbackQuery, button: Button, dialog_manager: DialogManager, selected_item: str):
    await callback.answer(selected_item)
    dialog_manager.dialog_data['task_name'] = selected_item
    await dialog_manager.next()

async def action_history_btn(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    if button.widget_id == 'del_his_btn':
        dialog_manager.dialog_data['action'] = 'delete'
    await dialog_manager.next()

async def confirm_history_btn(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    action = dialog_manager.dialog_data.get('action')
    user_id = dialog_manager.event.from_user.id
    title = dialog_manager.dialog_data.get('task_name')


    database = Database()
    if action == 'delete':
        database.delete_task(user_id,title)
        await callback.answer('deleted')
        await dialog_manager.switch_to(HisSG.history_task)