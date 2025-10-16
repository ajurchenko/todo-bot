from aiogram.fsm.state import StatesGroup, State


class MainSG(StatesGroup):
    start_step = State()