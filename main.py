# LastName: GICA

tasks = []

while True:
    print("\n==== TO-DO LIST MENU ====")
    print("1. View To-Do List")
    print("2. Add Task")
    print("3. Edit Task")
    print("4. Remove Task")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == '1':
        if not tasks:
            print("Your to-do list is empty.")
        else:
            print("Your To-Do List:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == '2':
        new_task = input("Enter a new task: ")
        tasks.append(new_task)
        print(f"Task '{new_task}' added.")

    elif choice == '3':
        if not tasks:
            print("Your to-do list is empty.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            try:
                task_num = int(input("Enter the task number to edit: "))
                if 1 <= task_num <= len(tasks):
                    new_task = input("Enter the new task: ")
                    tasks[task_num - 1] = new_task
                    print(f"Task {task_num} updated to '{new_task}'.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == '4':
        if not tasks:
            print("Your to-do list is empty.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            try:
                task_num = int(input("Enter the task number to remove: "))
                if 1 <= task_num <= len(tasks):
                    removed = tasks.pop(task_num - 1)
                    print(f"Task '{removed}' removed.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == '5':
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice. Please select from 1 to 5.")