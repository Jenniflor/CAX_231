import datetime
from task import Task
from colorama import Fore, Style, init
init(autoreset=True)
def add_task(task_list, title, due_date=None):
    parsed_date = None
    if due_date is not None:
        if isinstance(due_date, str):
            try:
                parsed_date = datetime.datetime.strptime(due_date, "%Y-%m-%d").date()
            except ValueError:
                print(f"Invalid date format: '{due_date}'. Please use YYYY-MM-DD.")
                return
        else:
            parsed_date = due_date

    task = Task(title, parsed_date)
    task_list.append(task)   
def complete_task(task_list, index):
    try:
        if index <0:
            raise IndexError
        task_list[index].completed = True
        print(f"Marked '{task_list[index].title}' as completed")
    except (IndexError, TypeError):
        print(f"Invalid task index: {index}.")
def delete_task(task_list,index):
    try:
        if index <0:
            raise IndexError
        removed = task_list.pop(index)
        print(f"Deleted '{removed.title}'.")
    except (IndexError, TypeError):
        print(f"Invalid task index: {index}.")
def list_tasks(task_list):
    if not task_list:
        print("Your to-do list is empty.")
        return
    today = datetime.date.today()
    for index, task in enumerate(task_list):
        overdue_tag = ""
        if task.due_date and not task.completed and task.due_date < today:
            overdue_tag = f" {Fore.RED}[OVERDUE]{Style.RESET_ALL}"
        print(f"{index}. {task}{overdue_tag}")
if __name__ == "__main__":
    my_tasks = []
    add_task(my_tasks, "The last lab you need to complete", "2040-11-11")
    add_task(my_tasks, "Buy Groceries", "2000-11-10")
    add_task(my_tasks, "Bad date test", "11-11-2040")  # triggers except block

    complete_task(my_tasks, 0)    # marks the first task complete
    complete_task(my_tasks, 98)   # triggers IndexError handling
    complete_task(my_tasks, -1)   # also caught as invalid
    list_tasks(my_tasks)
    delete_task(my_tasks, 1)      # deletes "Buy Groceries"
    delete_task(my_tasks, 70)     # triggers IndexError handling

    list_tasks(my_tasks)          # shows updated list