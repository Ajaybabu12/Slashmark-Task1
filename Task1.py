# Simple To-Do List (in memory, no save)

tasks = []

def show_menu():
    print("\n==== To-Do List ====")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Mark Task as Done")
    print("4. Remove Task")
    print("0. Exit")

while True:
    show_menu()
    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"title": task, "done": False})
        print("✅ Task added.")

    elif choice == "2":
        if not tasks:
            print("(No tasks yet)")
        else:
            for i, t in enumerate(tasks, 1):
                status = "✔" if t["done"] else "✗"
                print(f"{i}. [{status}] {t['title']}")

    elif choice == "3":
        num = int(input("Enter task number to mark done: "))
        if 1 <= num <= len(tasks):
            tasks[num-1]["done"] = True
            print("🎉 Task marked done.")
        else:
            print("Invalid task number.")

    elif choice == "4":
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num-1)
            print("🗑️ Task removed.")
        else:
            print("Invalid task number.")
    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
