# To-Do List Manager

A command-line task management application built with Python that allows users to organize, track, and manage their daily tasks.

## Features

- **Add Tasks:** Create new tasks with a name and completion status.
- **View Tasks:** Display all available tasks and their completion status.
- **Complete Tasks:** Mark existing tasks as completed.
- **Delete Tasks:** Remove tasks from the task list.
- **Save Tasks:** Store task data in a JSON file.
- **Load Tasks:** Retrieve previously saved tasks when the application starts.

## Technologies Used

- Python
- JSON
- Functions and Modules
- Lists and Dictionaries
- File Handling
- Exception Handling

## Project Structure

```text
To-Do List Manager/
├── main.py
├── tasks.py
├── storage.py
├── data.py
├── tasks.json
└── README.md
```

## How to Run

1. Make sure Python is installed.
2. Open the project folder in your terminal.
3. Run the application:

```bash
python main.py
```

## How It Works

The application uses a menu-driven interface that allows users to manage tasks through different operations.

The application is divided into modules to keep the code organized:

- `main.py` — Controls the application and displays the main menu.
- `tasks.py` — Handles adding, viewing, completing, and deleting tasks.
- `storage.py` — Handles saving and loading tasks using JSON.
- `data.py` — Stores the shared task list.
- `tasks.json` — Stores task records between application sessions.

## Data Persistence

The application uses Python's built-in JSON module to save task information to `tasks.json`.

This allows tasks to remain available even after the application is closed and reopened.

## Future Improvements

- Add task priorities.
- Add due dates.
- Allow users to edit existing tasks.
- Improve input validation.
- Add task filtering by completion status.

---