from aiogram.enums import ContentType
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Start, Select, Group, Button, Back, SwitchTo, Next, Row
from aiogram_dialog.widgets.text import Const, Format

from getters.history import show_completed_getter
from handlers.history_handlers import select_history_btn, action_history_btn, confirm_history_btn
from states.history_state import HisSG
from states.menu_start_state import MainSG

history_win = Window(
    Format("{MESSAGE}"),

    Group(
        Select(
            text=Format("{item}"),
            id="select_history_task",
            item_id_getter=lambda x: x,
            items='TASKS',
            on_click=select_history_btn
        ),
        width=1,
        id="group_history_task",
    ),

    Start(Const('Back to menu'), id='menu_btn', state=MainSG.start_step),
    getter = show_completed_getter,
    state = HisSG.history_task
)

select_action_history_win = Window(
    Const('What do you want to do?'),
    Row(
       Button(Const('Delete'), id='del_his_btn', on_click=action_history_btn),
    ),
    state=HisSG.action_history
)


confirm_win = Window(
    Const("Confirm?"),
    Button(Const('Yes!'), id = 'confirm_task', on_click=confirm_history_btn),
    state = HisSG.confirm_history_state
)

history_dialog = Dialog(
    history_win,
    select_action_history_win,
    confirm_win
)