import json
import os

# File to store tasks
todo_file = "todo.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(todo_file):
        with open(todo_file, "r") as f:
            return json.load(f)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(todo_file, "w") as f:
        json.dump(tasks, f, indent=4)

# Show all tasks
def show_tasks(tasks):
    if not tasks:
        print("\n✅ No tasks found!\n")
    else:
        print("\n📋 Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "✔ Done" if task["done"] else "❌ Not Done"
            print(f"{i}. {task['title']} [{status}]")
    print()

# Add a new task
def add_task(tasks):
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Task added! ✅")

# Mark task as done
def mark_done(tasks):
    show_tasks(tasks)
    try:
        choice = int(input("Enter task number to mark done: "))
        tasks[choice - 1]["done"] = True
        save_tasks(tasks)
        print("Task marked as done! ✔")
    except (ValueError, IndexError):
        print("⚠ Invalid choice!")

# Delete a task
def delete_task(tasks):
    show_tasks(tasks)
    try:
        choice = int(input("Enter task number to delete: "))
        removed = tasks.pop(choice - 1)
        save_tasks(tasks)
        print(f"Deleted task: {removed['title']}")
    except (ValueError, IndexError):
        print("⚠ Invalid choice!")

# Main program loop
def main():
    tasks = load_tasks()
    while True:
        print("""
=== TO-DO LIST MENU ===
1. Show Tasks
2. Add Task
3. Mark Task as Done
4. Delete Task
5. Exit
=======================
""")
        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye! 👋")
            break
        else:
            print("⚠ Invalid option, try again!")

if __name__ == "__main__":
    main()
