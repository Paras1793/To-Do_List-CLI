from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.txt")


def display_menu():
    print("\n---To-Do List---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")
    print("5. Mark a task as 'done'.")
    print("6. Sort tasks alphabetically.")


def load_tasks():
    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            tasks = file.readlines()
        return [task.strip() for task in tasks]
    except FileNotFoundError:
        return []


def add_task(task):
    with TASKS_FILE.open("a", encoding="utf-8") as file:
        file.write(task + "\n")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        for index,task in enumerate(tasks,start=1):
                print(f"{index}.{task}")

def remove_task(task_number):
    tasks = load_tasks()
    if 0 < task_number <= len(tasks):
        tasks.pop(task_number - 1)
        with TASKS_FILE.open("w", encoding="utf-8") as file:
            for task in tasks:
                file.write(task + "\n")
    else:
        print("Invalid task number.")

def mark_as_done(task_number):
    tasks = load_tasks()

    try:
        task_number = int(task_number)
    except ValueError:
        print("Please enter a valid task number.")
        return

    if 0 < task_number <= len(tasks):
        tasks[task_number - 1] = f"Done: {tasks[task_number - 1]}"
        with TASKS_FILE.open("w", encoding="utf-8") as file:
            for task in tasks:
                file.write(task + "\n")
    else:
        print("Invalid task number.")


if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("Choose an option (1-6): ")
        if choice == "1":
            view_tasks()
        elif choice == "2":
            task = input("Enter the task: ")
            add_task(task)
        elif choice == "3":
            view_tasks()
            try:
                task_num = int(input("Enter the task number to remove: "))
                remove_task(task_num)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            print("Exiting the App. Goodbye!")
            break
        elif choice == "5":
            view_tasks()
            task_num = input("Give Task number to be marked as 'Done': ")
            mark_as_done(task_num)
        elif choice == "6":
            # sorting tasks alphabetically
            tasks = load_tasks()
            tasks.sort()
            with TASKS_FILE.open("w",encoding="utf-8") as file:
                for task in tasks:
                    file.write(task+"\n")
        else:
            print("Invalid choice. Please select from 1 to 6.")