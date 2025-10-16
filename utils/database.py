import json
from datetime import datetime


class Database:
    def __init__(self):
        self._filename = "database.json"

    def add_task(self,user_id:int, title:str, time:int, reason:str):
        created_at = str(datetime.now())
        task = {
            'title' : title,
            'time' : time,
            'reason' : reason,
            'completed' : False,
            "created_at" : created_at,
            'finished_at': None
        }
        users = self.get_all_users()
        for item in users:
            if item.get('user_id') == user_id:
                item.get('tasks', []).append(task)
                self.rewrite_file(users)


    def all_user_tasks(self, user_id: int):
        """
        Get all user tasks, if not exist returns an empty list
        """
        users = self.get_all_users()
        for i in users:
            if i.get('user_id') == user_id:
                return i.get('tasks', [])
        return []

    def create_profile(self, user_id: int, username: str):
        """
        Add a new profile to the json file
        """
        created_at = str(datetime.now())
        profile = {
            'user_id': user_id,
            'user_name': username,
            'tasks': [],
            'created': created_at
        }
        users = self.get_all_users()
        for i in users:
            if i.get('user_id') == user_id:
                return
        users.append(profile)
        self.rewrite_file(users)

    def get_all_users(self) -> list:
        with open(self._filename, 'r', encoding="UTF-8") as file:
            data = json.loads(file.read())
            return data

    def rewrite_file(self, users: list):
        with open(self._filename, 'w', encoding='UTF-8') as file:
            file.write(json.dumps(users))

    def delete_task(self, user_id:int, title:str):
        users = self.get_all_users()
        for item in users:
            if item.get('user_id') == user_id:
                user_tasks = item.get('tasks', [])
                for i in user_tasks:
                    if i.get("title") == title:
                        user_tasks.remove(i)
                        self.rewrite_file(users)
                        return

    def completed_task(self,user_id:int, title:str):
        finished_at = str(datetime.now())
        users = self.get_all_users()
        for item in users:
            if item.get('user_id') == user_id:
                user_tasks = item.get('tasks', [])
                for i in user_tasks:
                    if i.get("title") == title:
                        i['completed'] = True
                        i['finished_at'] = finished_at
                        self.rewrite_file(users)
                        return
