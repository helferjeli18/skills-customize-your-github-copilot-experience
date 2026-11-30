# 📘 Assignment: Persistent Data with JSON

## 🎯 Objective

Build a small task tracker that saves and loads its data as JSON. Practice reading and writing structured files so tasks remain available after the program exits.

## 📝 Tasks

### 🛠️ Load and Save Tasks

#### Description
Complete the file-handling functions in the starter code so the program can load tasks from a JSON file and save updates back to it.

#### Requirements
Completed program should:

- Use Python's built-in `json` module to read and write `tasks.json`.
- Return an empty task list when `tasks.json` does not exist yet.
- Store each task as an object with a description and a completion status.
- Write valid, human-readable JSON using UTF-8 encoding.


### 🛠️ Add and Display Tasks

#### Description
Let the user add tasks and display the current list with a clear status for each task.

#### Requirements
Completed program should:

- Add a new task with an incomplete status.
- Display each task with a number, description, and status.
- Keep the task list in memory while the program is running.


### 🛠️ Complete Tasks and Persist Changes

#### Description
Let the user mark a task as complete, then save the updated task list so it is preserved for the next run.

#### Requirements
Completed program should:

- Mark the selected task as complete without changing other tasks.
- Save additions and completion changes to `tasks.json`.
- Load the saved tasks when the program starts again.
- Show a helpful message when the selected task number is not in the list.
