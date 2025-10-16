from aiogram.fsm.state import StatesGroup, State

class ShowSG(StatesGroup):
    show_task = State()
    action_task = State()
    confirm_task = State()