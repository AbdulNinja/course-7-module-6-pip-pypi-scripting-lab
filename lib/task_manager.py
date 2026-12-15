
import json
import os


class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.next_id = 1

        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)

            self.tasks = data.get("tasks", [])
            self.next_id = data.get("next_id", 1)

    def save_tasks(self):
        data = {
            "tasks": self.tasks,
            "next_id": self.next_id
        }

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def add_task(self, user, title):
        task = {
            "id": self.next_id,
            "user": user,
            "title": title,
            "completed": False
        }

        self.tasks.append(task)
        self.next_id += 1

        self.save_tasks()

        return task

    def complete_task(self, user, task_id):
        for task in self.tasks:
            if task["id"] == task_id and task["user"] == user:
                task["completed"] = True
                self.save_tasks()
                return True

        return False

    def list_tasks(self, user):
        user_tasks = [
            task for task in self.tasks
            if task["user"] == user
        ]

        return user_tasks
