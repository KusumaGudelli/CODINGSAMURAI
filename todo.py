tasks = []

try:
    with open("tasks.txt", "r") as file:
        tasks = file.read().splitlines()
except FileNotFoundError:
    tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter choice (1/2/3/4): ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        with open("tasks.txt", "w") as file:
            for t in tasks:
                file.write(t + "\n")
        print("Task added")

    elif choice == "2":
        if not tasks:
            print("No tasks found")
        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")

    elif choice == "3":
        if not tasks:
            print("No tasks to delete")
        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                with open("tasks.txt", "w") as file:
                    for t in tasks:
                        file.write(t + "\n")
                print("Task deleted")
            else:
                print("Invalid task number")

    elif choice == "4":
        print("Exiting application")
        break

    else:
        print("Invalid choice")
