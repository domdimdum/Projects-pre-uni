import json

file_name = "todo_list.json"

def load_task():
    try:
        with open(file_name, 'r') as file:
            return json.load(file)
    except:
        return {"todos": []}

def save_task(tasks):
    try:
        with open(file_name, 'w') as file:
            json.dump(tasks, file)
    except:
        print("Error saving tasks.")

def add_task(tasks):
    description = input("Enter the task description: ").strip()
    if description:
        tasks["todos"].append({"description": description, "completed": False})
        save_task(tasks)
        print("Task added successfully.")
    else:
        print("Task description cannot be empty.")

def complete_task(tasks):
    try:
        task_number = int(input("Enter the task number to complete: "))
        if 1 <= task_number < len(tasks["todos"]):
            tasks["todos"][task_number -1]["completed"] = True
            save_task(tasks)
            print("Task marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def view_tasks(tasks):
    print()
    list_tasks = tasks["todos"]
    if len(list_tasks) == 0:
        print("No tasks available.")
    else:
        print("Your To-Do List: ")
        for idx, task in enumerate(list_tasks):
            status = "✔️" if task["completed"] else "❌"
            print(f"{idx + 1}. {task['description']} | [{status}]")


def main():
    tasks = load_task()

    while True:
        print("\nTo-Do List:")
        print("1. View Task")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            print("Exiting the To-Do List application.")
            break
        else:
            print("Invalid option, please try again.")

main()