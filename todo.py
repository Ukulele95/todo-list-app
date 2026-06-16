import json
import sys
tasks = []

def broken_file():
    global tasks
    print("""Something is wrong with your file.
    Do you want to
    1 - close the program
    2 - start a new file?""")
    while True:
        failsafe = input()
        if failsafe == "1":
            sys.exit(0)
        elif failsafe == "2":
            tasks = []
            save_list()
            break
        else:
            print("Please enter 1 or 2.")

def load_list():
    global tasks
    try:
        with open("tasks.json", "r") as file:
            loaded = json.load(file)
            if isinstance(loaded, list) and all(isinstance(item, dict) for item in loaded):
                tasks = loaded
            else:
                broken_file()
    except (FileNotFoundError, json.JSONDecodeError):
        broken_file()


def save_list():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def main():
    while True:
        print("What would you like to do?")
        print("""
        1. Add task
        2. View tasks
        3. Remove task
        4. Exit
        """)
        user_choice = input()

        if user_choice == "1":
            add_task()
        elif user_choice == "2":
            view_tasks()
        elif user_choice == "3":
            remove_task()
        elif user_choice == "4":
            print("Goodbye")
            break
        else:
            print("This input isn't valid. Please choose a number from the list.")

def add_task():
    print("Which task should be added?")
    added_task = input()
    task = {
        "name": added_task,
        "status": True
    }
    tasks.append(task)
    print(f"{added_task} was added to the list.")
    save_list()

def view_tasks():
    if tasks:
        print("Your list contains the following tasks:")
        for number, task in enumerate(tasks, start=1):
            status_print = 'Not done' if task['status'] else 'Done'
            print(f"{number}. {task['name']} -- {status_print}")
    else:
        print("There are no items in your list.")

def remove_task():
    if tasks:
        while True:
            view_tasks()
            print("Select the number of the task you want to remove.")
            try:
                choice_remove = int(input())
                if choice_remove <= len(tasks) and choice_remove > 0:
                    removed_task = tasks.pop(choice_remove - 1)
                    print(f"{removed_task['name']} was removed from your list.")
                    save_list()
                    break
                else:
                    print("Your input wasn't valid. Please choose a number from the list.")
            except ValueError:
                print("Your input wasn't valid. Please choose a number from the list.")
    else:
        print("There are no items in your list.")

load_list()
main()
