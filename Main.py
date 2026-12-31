import json
import os
from datetime import datetime


# LOAD TASKS
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data

            print("Warning: Invalid task data.")
            return recover_backup()

    except FileNotFoundError:
        print("No saved tasks found. Starting with an empty list.")
        return []

    except json.JSONDecodeError:
        print("Warning: tasks.json is damaged.")
        return recover_backup()


# RECOVER BACKUP
def recover_backup():
    try:
        with open("tasks_backup.json", "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            print("Backup recovered successfully!")

            with open("tasks.json", "w") as file:
                json.dump(data, file, indent=4)

            return data

        print("Backup file is also invalid.")
        return []

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        print("No valid backup found.")
        return []


# SAVE TASKS
def save_tasks():
    try:
        with open("tasks.tmp", "w") as file:
            json.dump(tasks, file, indent=4)

        if os.path.exists("tasks.json"):
            if not backup_tasks():
                print("Save cancelled to protect existing data.")
                return False

        os.replace("tasks.tmp", "tasks.json")
        return True

    except OSError as error:
        print(f"Error saving tasks: {error}")
        return False


# CREATE BACKUP
def backup_tasks():
    try:
        with open("tasks.json", "r") as source:
            data = json.load(source)

        if not isinstance(data, list):
            print("Backup skipped: Invalid task data.")
            return False

        with open("tasks_backup.json", "w") as backup:
            json.dump(data, backup, indent=4)

        return True

    except (json.JSONDecodeError, OSError):
        print("Backup skipped: Original file is not valid.")
        return False


# LOAD DATA AFTER DEFINING FUNCTIONS
tasks = load_tasks()


# ADD TASK
def add_task(title):

    if not title:
        print("Task title cannot be empty!")
        return

    due_date = input(
        "Enter due date (YYYY-MM-DD), or press Enter to skip: "
    ).strip()

    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format! Use YYYY-MM-DD.")
            return
    else:
        due_date = None

    if tasks:
        new_id = max(task["id"] for task in tasks) + 1
    else:
        new_id = 1

    new_task = {
        "id": new_id,
        "title": title,
        "due_date": due_date,
        "done": False
    }

    tasks.append(new_task)

    if save_tasks():
        print(f"Task added successfully! ID: {new_id}")
    else:
        tasks.remove(new_task)
        print("Task could not be saved.")


# LIST TASKS
def list_tasks():

    if not tasks:
        print("No tasks found!")
        return

    sorted_tasks = sorted(
        tasks,
        key=lambda task: (
            task["done"],
            task["due_date"] is None,
            task["due_date"] or ""
        )
    )

    for task in sorted_tasks:

        if task["done"]:
            status = "[x]"
        else:
            status = "[ ]"

        if task["due_date"]:
            print(
                f'{status} {task["id"]}: '
                f'{task["title"]} (due {task["due_date"]})'
            )
        else:
            print(f'{status} {task["id"]}: {task["title"]}')


# MARK TASK AS DONE
def mark_done(task_id):

    for task in tasks:
        if task["id"] == task_id:

            if task["done"]:
                print("Task is already completed!")
                return

            task["done"] = True

            if save_tasks():
                print("Task marked as done!")
            else:
                task["done"] = False
                print("Could not save task status.")

            return

    print("Task not found!")


# DELETE TASK
def delete_task(task_id):

    for task in tasks:
        if task["id"] == task_id:

            tasks.remove(task)

            if save_tasks():
                print("Task removed successfully!")
            else:
                tasks.append(task)
                print("Could not delete task.")

            return

    print("Task not found!")


# MAIN PROGRAM
while True:

    command = input("\nTodo> ").strip()

    if command.startswith("add "):
        title = command[4:].strip()
        add_task(title)

    elif command == "list":
        list_tasks()

    elif command.startswith("done "):
        try:
            task_id = int(command[5:].strip())
            mark_done(task_id)
        except ValueError:
            print("Use a number, for example: done 3")

    elif command.startswith("delete "):
        try:
            task_id = int(command[7:].strip())
            delete_task(task_id)
        except ValueError:
            print("Use a number, for example: delete 3")

    elif command == "quit":
        print("Goodbye!")
        break

    else:
        print("Invalid command! Choose add, list, done, delete or quit.")