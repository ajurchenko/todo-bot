from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.kbd import Row, Button, Start
from aiogram_dialog.widgets.text import Const

from states import AddSG
from states.history_state import HisSG
from states.menu_start_state import MainSG
from states.show_state import ShowSG

start_win = Window(
    Const("Вітаємо..."),
    Row(
        Start(Const("Add task"), id="add_task", state=AddSG.add_task),
        Start(Const("Show tasks"), id="show_task", state=ShowSG.show_task),
    ),

    Start(Const("History"), id="history_task", state=HisSG.history_task),
    state=MainSG.start_step
)

main_dialog = Dialog(
    start_win
)