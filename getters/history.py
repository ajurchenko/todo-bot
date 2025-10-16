from aiogram_dialog import DialogManager

from utils.database import Database


async def show_completed_getter(dialog_manager: DialogManager, **kwargs) -> dict:
    user_id = dialog_manager.event.from_user.id
    database = Database()
    tasks = database.all_user_tasks(user_id)
    message = "Tasks:\n"
    names = []
    number = 0
    for i in tasks:
        number += 1
        if not i.get("completed"):
            continue
        title = i.get('title', '')
        finished_at = i.get('finished_at', '')
        reason = i.get('reason', '')
        message += f'№ {number} \nTitle: {title} \nFinished at: {finished_at} \nReason: {reason}\n\n'
        names.append(title)

    return {
        "MESSAGE": message,
        'TASKS': names
    }

