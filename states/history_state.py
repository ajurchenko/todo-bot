from aiogram.fsm.state import StatesGroup, State

class HisSG(StatesGroup):
    history_task = State()
    delete_history_state = State()
    action_history = State()
    confirm_history_state = State()