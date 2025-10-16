from aiogram.types import CallbackQuery
from aiogram_dialog import DialogManager
from aiogram_dialog.widgets.kbd import Button

from states.show_state import ShowSG
from utils.database import Database


async def select_task_btn(callback: CallbackQuery, button: Button, dialog_manager: DialogManager, selected_item: str):
    await callback.answer(selected_item)
    dialog_manager.dialog_data['task_name'] = selected_item
    await dialog_manager.next()

async def action_task_btn(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    if button.widget_id == 'del_btn':
        dialog_manager.dialog_data['action'] = 'delete'
    else:
        dialog_manager.dialog_data['action'] = 'done'
    await dialog_manager.next()

async def confirm_task_btn(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    action = dialog_manager.dialog_data.get('action')
    user_id = dialog_manager.event.from_user.id
    title = dialog_manager.dialog_data.get('task_name')


    database = Database()
    if action == 'delete':
        database.delete_task(user_id,title)
        await callback.answer('deleted')
        await dialog_manager.switch_to(ShowSG.show_task)
    else:
        database.completed_task(user_id,title)
        await callback.answer("done")
        await dialog_manager.switch_to(ShowSG.show_task)
