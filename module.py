import json
from datetime import datetime

def getItem(list, index):

    try: return list[index]
    except IndexError: return None

def findTask(taskList, id):

    for task in taskList:

        if task["id"] == id: return task
###
        

def load():

    with open("tasks.json", "r") as file:
        return json.load(file)

def save(data):

    with open("tasks.json", "w") as file:
        json.dump(data, file, indent=4)
###


def _add(desc):

    data = load()
    id = data['next-id']
    
    now = datetime.now()
    formatted = now.strftime("%Y-%m-%d %H:%M:%S")

    data["task-list"].append({

        "id": id,
        "description": desc,
        "status": "todo",
        "createdAt": formatted,
        "updatedAt": formatted,

    })
    
    print(f"Task added successfully (ID: {id})\n")
    data["next-id"] += 1
    save(data)

def _list(status=None):

    data = load()

    for task in data["task-list"]:

        if status and task["status"] != status: continue
        print("\n", task)

    print()

def _delete(id: int):

    data = load()

    for i in range(len(data['task-list'])):

        task = data['task-list'][i]
        if task['id'] != id: continue

        data['task-list'].pop(i)
        break

    save(data)
    print("\nTask deleted\n")

def _update(id: int, desc: str):

    data = load()
    task = findTask(data['task-list'], id)
    if not task: return

    task['description'] = desc

    now = datetime.now()
    formatted = now.strftime("%Y-%m-%d %H:%M:%S")
    task['updatedAt'] = formatted

    save(data)
    print("\nTask updated\n")

def _clear():

    save({

        "task-list": [],
        "next-id": 1

    })
    print("\nTask list cleared\n")

def _mark_in_progress(id):

    data = load()
    task = findTask(data["task-list"], id)
    if not task: return

    task['status'] = 'in-progress'
    save(data)
    print("\nTask status changed\n")

def _mark_done(id):

    data = load()
    task = findTask(data['task-list'], id)
    if not task: return

    task['status'] = 'done'
    save(data)
    print("\nTask status changed\n")