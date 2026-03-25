import sys
import module

args = sys.argv

command = module.getItem(args, 1)
if not command:
    print("No command provided")
    exit()



if command == "add":

    desc = module.getItem(args, 2)
    if not desc:
        print('Missing task description')
        exit()

    module._add(desc)


elif command == "list":

    status = module.getItem(args, 2)
    module._list(status)


elif command == "delete":

    id = module.getItem(args, 2)
    if not id:
        print('Missing task id')
        exit()

    try: id = int(id)
    except ValueError:
        print("A number was expected for task id")
        exit()

    module._delete(id)
        

elif command == "update":

    id = module.getItem(args, 2)
    if not id:
        print('Missing task id')
        exit()

    try: id = int(id)
    except ValueError:
        print("A number was expected for task id")
        exit()
    
    desc = module.getItem(args, 3)
    if not desc:
        print('Missing task description')
        exit()

    module._update(id, desc)


elif command == "clear":

    module._clear()


elif command == "mark-in-progress":

    id = module.getItem(args, 2)
    if not id: 
        print("Missing task id")
        exit()

    try: id = int(id)
    except ValueError:
        print("A number was expected for task id")
        exit()

    module._mark_in_progress(id)


elif command == "mark-done":

    id = module.getItem(args, 2)
    if not id: 
        print("Missing task id")
        exit()

    try: id = int(id)
    except ValueError:
        print("A number was expected for task id")
        exit()

    module._mark_done(id)