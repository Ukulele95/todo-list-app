tasks = []

def load_list():
    try:
        with open("tasks.txt", "r") as file:
            for task in file:
                tasks.append(task.strip())
    except FileNotFoundError:
        pass

def save_list():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def main():
    while True:
        print("""
        1. Add task
        2. View tasks
        3. Remove task
        4. Exit
        """)
        print("What would you like to do?")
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
    tasks.append(added_task)
    print(f"{added_task} was added to the list.")
    save_list()

def view_tasks():
    if tasks:
        print("Your list contains the following tasks:")
        for number, task in enumerate(tasks, start=1):
            print(f"{number}. {task}")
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
                    print(f"{removed_task} was removed from your list.")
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
