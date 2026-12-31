# Python To-Do Manager

A command-line To-Do Manager built using Python. It allows users to create, view, complete and delete tasks with optional due dates.

## Features

- Add new tasks with optional due dates.
- View all tasks sorted by completion status and due date.
- Mark tasks as completed.
- Delete tasks using their IDs.
- Store tasks persistently using JSON.
- Handle missing or damaged JSON files.
- Validate due dates and task IDs.

## Technologies Used

- Python
- JSON
- OS module

## How to Run

1. Clone or download this repository.
2. Open the project folder in a terminal.
3. Run:

```bash
python main.py
```

## Available Commands

| Command | Description |
|---|---|
| `add Task title` | Add a new task |
| `list` | Display all tasks |
| `done 1` | Mark task with ID 1 as completed |
| `delete 1` | Delete task with ID 1 |
| `quit` | Exit the program |

## Data Storage

Tasks are stored in `tasks.json`. The program loads saved tasks when it starts and saves changes automatically.

## Example

```text
Todo> add Learn Python
Enter due date: 2026-12-31
Task added successfully!, ID: 1

Todo> list
[ ] 1: Learn Python (due 2026-12-31)

Todo> done 1
ID is marked as done!
```

## Author

HARAHIT KURMI 