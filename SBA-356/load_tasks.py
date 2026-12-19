import os
import datetime
from task import Task
from todolist import add_task, complete_task, delete_task, list_tasks

TASKS_FILE = "tasks.txt"


def load_tasks(filename=TASKS_FILE):
    tasks = []
    if not os.path.exists(filename):
        return tasks

    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                title = parts[0]
                due_str = parts[1] if len(parts) > 1 and parts[1] else None
                completed = (parts[2] == "True") if len(parts) > 2 else False

                due_date = None
                if due_str:
                    due_date = datetime.date.fromisoformat(due_str)

                tasks.append(Task(title, due_date, completed))
    except (OSError, ValueError) as e:
        print(f"Could not load tasks from {filename}: {e}")

    return tasks


def save_tasks(tasks, filename=TASKS_FILE):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            for task in tasks:
                due_str = task.due_date.isoformat() if task.due_date else ""
                f.write(f"{task.title}|{due_str}|{task.completed}\n")
        print(f"Saved {len(tasks)} task(s) to {filename}.")
    except OSError as e:
        print(f"Failed to save tasks to {filename}: {e}")