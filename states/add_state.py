from aiogram.fsm.state import StatesGroup, State

class AddSG(StatesGroup):
    add_task: State = State()
    add_time = State()
    add_reason = State()
    confirm = State()