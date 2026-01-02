from storage import load_tasks, save_tasks
from models import create_task

def add_task():
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    tasks = load_tasks()
    task_id = len(tasks) + 1
    tasks.append(create_task(task_id, title))
    save_tasks(tasks)
    print("Task added successfully.")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        status = "✓" if task["completed"] else "✗"
        print(f'{task["id"]}. {task["title"]} [{status}]')

def update_task():
    tasks = load_tasks()
    view_tasks()
    try:
        task_id = int(input("Enter task ID to update: "))
        for task in tasks:
            if task["id"] == task_id:
                new_title = input("Enter new title: ").strip()
                if new_title:
                    task["title"] = new_title
                    save_tasks(tasks)
                    print("Task updated.")
                    return
        print("Invalid task ID.")
    except ValueError:
        print("Invalid input.")

def delete_task():
    tasks = load_tasks()
    view_tasks()
    try:
        task_id = int(input("Enter task ID to delete: "))
        tasks = [t for t in tasks if t["id"] != task_id]
        save_tasks(tasks)
        print("Task deleted.")
    except ValueError:
        print("Invalid input.")

def mark_complete():
    tasks = load_tasks()
    view_tasks()
    try:
        task_id = int(input("Enter task ID to mark complete: "))
        for task in tasks:
            if task["id"] == task_id:
                task["completed"] = True
                save_tasks(tasks)
                print("Task marked as complete.")
                return
        print("Invalid task ID.")
    except ValueError:
        print("Invalid input.")

def main():
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            mark_complete()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
