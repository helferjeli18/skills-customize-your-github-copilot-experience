"""Starter code for the persistent task tracker assignment."""

import json
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Load tasks from the JSON file, or return an empty list if it is missing."""
    # TODO: Check whether TASKS_FILE exists.
    # If it does, open it as UTF-8 and return the data from json.load().
    # If it does not, return an empty list.
    pass


def save_tasks(tasks):
    """Write the task list to the JSON file."""
    # TODO: Open TASKS_FILE for writing with UTF-8 encoding.
    # Use json.dump() with indentation to make the file readable.
    pass


def add_task(tasks, description):
    """Add a task with an incomplete status."""
    # TODO: Append a dictionary with "description" and "completed" fields.
    pass


def display_tasks(tasks):
    """Print each task with its number and completion status."""
    # TODO: Use enumerate() to display tasks starting at number 1.
    pass


def complete_task(tasks, task_number):
    """Mark a numbered task complete; return False if its number is invalid."""
    # TODO: Check the task number, update the matching task, and return True.
    # Return False if the number does not match a task in the list.
    pass


def main():
    tasks = load_tasks()

    # TODO: Add a simple menu to display tasks, add a task, complete a task,
    # and quit. Save the task list after each change.
    pass


if __name__ == "__main__":
    main()
