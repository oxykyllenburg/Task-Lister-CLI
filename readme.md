## Task Lister CLI

is a simple command line interface program to list your task

https://roadmap.sh/projects/task-tracker

## Commands:

- add [task description]
- delete [task id]
- update [task id] [task description]
- mark-in-progress [task id]
- mark-done [task id]
- list
- clear

## Examples:

```bash
# Adding a new task
.\task-cli add "Buy groceries"

# Updating and deleting task
.\task-cli update 1 "Buy fruits"
.\task-cli delete 1

# Marking a task as in progress or done
.\task-cli mark-in-progress 1
.\task-cli mark-done 1

# Show all listed tasks
.\task-cli list

# Show listed tasks by status
.\task-cli list todo
.\task-cli list in-progress
.\task-cli list done
```