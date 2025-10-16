from aiogram.enums import ContentType
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Start, Select, Group, Button, Back, SwitchTo, Next, Row
from aiogram_dialog.widgets.text import Const, Format

from getters.tasks import show_task_getter
from handlers.show_handlers import select_task_btn, action_task_btn, confirm_task_btn
from states.menu_start_state import MainSG
from states.show_state import ShowSG

show_task = Window(
    Format("{MESSAGE}"),

    Group(
        Select(
            text=Format("{item}"),
            id="select_task",
            item_id_getter=lambda x: x,
            items='TASKS',
            on_click=select_task_btn
        ),
        width=2,
        id="group_task",
    ),

    Start(Const('Back to menu'), id='menu_btn', state=MainSG.start_step),
    state=ShowSG.show_task,
    getter=show_task_getter
)

select_action_win = Window(
    Const('What do you want to do?'),
    Row(
       Button(Const('Delete'), id='del_btn', on_click=action_task_btn),
       Button(Const('Complete'), id='done_btn', on_click=action_task_btn),
    ),
    state=ShowSG.action_task
)

confirm_win = Window(
    Const("Confirm?"),
    Button(Const('Yes!'), id = 'confirm_task', on_click=confirm_task_btn),
    state = ShowSG.confirm_task
)

show_tasks_dialog = Dialog(
    show_task,
    select_action_win,
    confirm_win
)