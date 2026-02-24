tasks = []

while True:
    print("----To Do Task----")
    print("1)View task")
    print("2)Add task")
    print("3)Remove task")
    print("4)Exit")
    choice = input("Enter your choice : ")
    if choice=="1":
        print(tasks)
    elif choice=="2":
        task = input("Enter the task to add : ")
        tasks.append(task)
        print("Added!!")
    elif choice=="3":
        task = input("Enter the task to remove : ")
        if task in tasks:
             tasks.remove(task)
             print("Task removed!!")
        else:
            print("Task not found!!")
    elif choice=="4":
        break                