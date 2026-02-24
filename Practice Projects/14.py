Tasks = []

while True:
    print("__To Do List__")
    print("1 to Add Task")
    print("2 to View Task")
    print("3 to Remove Task")
    print("4 to Exit")
    choice = input("Enter Your Choice : ")
    if choice=="1":
        task = input("Enter The Task To Add : ")
        Tasks.append(task)
        print("ADDED!!")
    elif choice=="2":
        for task in Tasks:
            print(task)
    elif choice=="3":
        task = input("Enter the Task to Remove : ")
        if task in Tasks:
            Tasks.remove(task)
            print("Removed!!")
        else:
            print("Not Found!")
    elif choice=="4":
        break                    