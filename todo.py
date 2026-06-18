import json
import sys
from pathlib import Path

tasks = []

def start_sequence():
    global tasks
    print("Welcome!")
    print("""This is a To-Do-List.
Let me prep everything for you...""")
    if Path("tasks.json").exists():
        load_list()
    else:
        print("""You currently have no saved List.
        What would you like to do?
        1 - close the program
        2 - start a new file?""")
        while True:
            failsafe = input()
            if failsafe == "1":  # Exit program
                sys.exit(0)
            elif failsafe == "2":  # Continue with empty list
                tasks = []
                save_list()
                break
            else:
                fail_msg()
    print("Everything has been prepared.")
    input("Press any button to begin... ")

def broken_file():              #What to do if file is broken?
    global tasks
    print("""Something is wrong with your file.
    Do you want to
    1 - close the program
    2 - start a new file?""")
    while True:
        failsafe = input()
        if failsafe == "1":     #Exit program
            sys.exit(0)
        elif failsafe == "2":   #Continue with empty list
            tasks = []
            save_list()
            break
        else:
            fail_msg()

def load_list():        #loads the saved list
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


def save_list():        #Saves the current list
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def fail_msg():
    print("Your input wasn't valid. Please choose a number from the list.")

def main():
    start_sequence()
    while True:
        print("What would you like to do?")
        print("""
        1. Add task
        2. View tasks
        3. Remove 
        4. Mark task as done
        5. Exit
        """)
        user_choice = input()

        if user_choice == "1":
            add_task()
        elif user_choice == "2":
            view_tasks()
        elif user_choice == "3":
            remove_task()
        elif user_choice == "4":
            mark_done()
        elif user_choice == "5":
            print("Goodbye! -- Press any button to end program.")
            input()
            sys.exit(0)
        else:
            fail_msg()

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
                    fail_msg()
            except ValueError:
                fail_msg()
    else:
        print("There are no items in your list.")

def mark_done():
    if tasks:
        while True:
            view_tasks()
            print("Which task do you want to mark as done?")
            try:
                choice_mark = int(input())
                if choice_mark <= len(tasks) and choice_mark > 0:
                    choice_mark -= 1
                    tasks[choice_mark]['status'] = False
                    print(f"{tasks[choice_mark]['name']} was marked as done.")
                    save_list()
                    break
                else:
                    fail_msg()
            except ValueError:
                fail_msg()
    else:
        print("There are no items in your list.")

if __name__ == "__main__":
    main()
