from aiogram_dialog import DialogManager

from collections import defaultdict

from utils.database import Database

# {"title": "test1", "time": "test2", "reason": null, "created_at:///}
async def show_task_getter(dialog_manager: DialogManager, **kwargs) -> dict:
    user_id = dialog_manager.event.from_user.id
    database = Database()
    tasks = database.all_user_tasks(user_id)
    message = "Tasks:\n"
    names = []
    for i in tasks:
        if i.get("completed"):
            continue
        title = i.get('title', '')
        time = i.get('time', '')
        reason = i.get('reason', '')
        message += f'Title: {title} \nTime: {time} \nReason: {reason}\n'
        names.append(title)

    return {
        "MESSAGE": message,
        'TASKS': names
    }