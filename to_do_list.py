import json

FILENAME = "tasks.json"

def load_tasks():
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file)

def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for i, task in enumerate(tasks):
        status = "✔" if task["done"] else "✘"
        print(f"{i+1}. {task['task']} [{status}]")

def add_task(tasks):
    task = input("Enter task: ")
    tasks.append({"task": task, "done": False})

def delete_task(tasks):
    view_tasks(tasks)
    num = int(input("Enter task number to delete: ")) - 1
    if 0 <= num < len(tasks):
        tasks.pop(num)

def mark_done(tasks):
    view_tasks(tasks)
    num = int(input("Enter task number to mark complete: ")) - 1
    if 0 <= num < len(tasks):
        tasks[num]["done"] = True

def main():
    tasks = load_tasks()

    while True:
        print("\n1.Add 2.View 3.Delete 4.Mark Done 5.Save & Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            save_tasks(tasks)
            break
        else:
            print("Invalid choice")

main()