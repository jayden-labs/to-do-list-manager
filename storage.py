import json

from data import tasks


def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)


def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("This file does not exist!")
        return

    tasks.clear()
    tasks.extend(data)
