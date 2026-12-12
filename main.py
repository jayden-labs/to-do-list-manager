from data import running
from storage import load_tasks, save_tasks
from tasks import add_task, complete_task, delete_task, view_tasks


def main():
    load_tasks()
    while running:
        print("\n----- To Do Manager -----")
        print("\n1. Add a Task")
        print("2. View all Tasks")
        print("3. Complete a Task")
        print("4. Delete a Task")
        print("5. Exit")

        try:
            choice = int(input("Choose an Option: ").strip())
        except ValueError:
            print("Invalid Input!")
            continue

        if choice < 1 or choice > 5:
            print("Invalid Choice!")
            continue

        if choice == 1:
            add_task()
        elif choice == 2:
            view_tasks()
        elif choice == 3:
            complete_task()
        elif choice == 4:
            delete_task()
        elif choice == 5:
            save_tasks()
            print("Exiting...")
            break


if __name__ == "__main__":
    main()
