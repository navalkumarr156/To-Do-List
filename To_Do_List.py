tasks = []

while True:
    print("--- To-Do List ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print(f"{task} added successfully")
    elif choice == "2":
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    elif choice == "3":
        task_num = int(input("Enter task number to remove: "))
        if 0 <  task_num <= len(tasks):
            tasks.pop(task_num -1)
            print(f"{task} removed successfully.")
    elif choice == "4":
        break
    else:
        print("Invalid choice!")