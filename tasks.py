from data import tasks


def add_task():
    print("\n ------ Add a Task -----")
    name = input("Name: ").strip().title()

    tasks.append({"name": name, "completed": False})


def view_tasks():
    print("\n ------ View All Tasks -----")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['name']} -> {task['completed']}")

    if not tasks:
        print("No tasks available.")
        return


def complete_task():
    print("\n ------ Complete a Task -----")
    found = False
    name = input("Task name: ").strip().title()

    for task in tasks:
        if task.get("name") == name:
            task["completed"] = True
            found = True
            print(f"{name} marked as completed!")
            return

    if not found:
        print("Task not found!")
        return


def delete_task():
    print("\n ------ Delete a Task -----")
    found = False
    name = input("Task name: ").strip().title()

    for task in tasks:
        if task.get("name") == name:
            tasks.remove(task)
            found = True
            print("Task successfully deleted!")
            return

    if not found:
        print("That task does not exist!")
