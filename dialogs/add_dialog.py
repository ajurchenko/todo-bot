from aiogram.enums import ContentType
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Start, Select, Group, Button, Back, SwitchTo, Next
from aiogram_dialog.widgets.text import Const, Format

from handlers.add_handlers import handle_title_msg, handle_time_msg, handle_confirm_btn, handle_reason_msg
from states import AddSG

add_task_win = Window(
    Const('Add task title'),
    MessageInput(handle_title_msg, content_types=[ContentType.TEXT]),
    state=AddSG.add_task
)

add_time_win = Window(
Const('Add task time'),
    MessageInput(handle_time_msg, content_types=[ContentType.TEXT]),
    Next(Const('Skip')),
    state=AddSG.add_time
)

add_reason_win = Window(
Const('Add task reason'),
    MessageInput(handle_reason_msg, content_types=[ContentType.TEXT]),
    state=AddSG.add_reason
)

confirm_win = Window(
    Const("Confirm"),
    Button(Const("Yes!"), id='create_task_btn', on_click=handle_confirm_btn),
    state = AddSG.confirm
)

add_task_dialog = Dialog(
    add_task_win,
    add_time_win,
    add_reason_win,
    confirm_win
)