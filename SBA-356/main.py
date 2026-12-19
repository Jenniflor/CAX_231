from todolist import add_task, complete_task, delete_task, list_tasks
from task import Task 
from load_tasks import load_tasks, save_tasks
def print_main_menu():
    print("\n--- To-Do List Manager ---")
    print("(A) Add a new task")
    print("(C) Mark a task as completed")
    print("(D) Delete a task")
    print("(L) List all tasks")
    print("(Q) Quit")


def main():
    tasks = load_tasks()

    while True:
        print_main_menu()
        choice = input("Choose an option:").strip().upper()

        if choice == "A":
            title = input("Task title:").strip()
            due_date = input("Due date (YYYY-MM-DD or blank):").strip() or None
            add_task(tasks, title, due_date)
        elif choice == "C":
            list_tasks(tasks)
            try:
                index = int(input("Enter task index to complete: "))
                complete_task(tasks, index)
            except ValueError:
                print("Please enter a valid whole number")

        elif choice == "D":
            list_tasks(tasks)
            try:
                index = int(input("Enter task index to delete:"))
                delete_task(tasks, index)
            except ValueError:
                print("Please enter a valid whole number.")

        elif choice == "L":
            list_tasks(tasks)
        elif choice == "Q":
             save = input("Save tasks to file before quitting? (y/n): ").strip().lower()
             if save == "y":
                save_tasks(tasks)
                list_tasks(tasks)  # prints the saved tasks so you can verify
             break

        else:
            print("Invalid option. Choose A, C, D, L, or Q.")
if __name__ == "__main__":
    main()      