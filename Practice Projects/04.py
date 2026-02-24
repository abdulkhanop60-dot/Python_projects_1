contacts = {}

while True:
    print("----Contacts----")
    print("1)Add contact")
    print("2)Search contact")
    print("3)Delete contact")
    print("4)View contacts")
    print("5)Exit")
    choice = input("Enter your choice : ")
    if choice=="1":
        name = input("Enter The Name : ")
        number = input("Enter The Number : ")
        contacts[name] = number
        print("Added!")
    elif choice=="2":
        name = input("Enter The Name : ")
        if name in contacts:
            print(f"{name}:{number}")
        else:
            print("Invalid Name!!")
    elif choice=="3":
        name = input("Enter The Name : ")
        if name in contacts:
            del contacts[name]
        else:
            print("Invalid Name!!")
    elif choice=="4":
        if contacts:
            print("All Contacts!")
            for name,number in contacts.items():
                print(f"{name} : {number}")
        else:
            print("No Contact")        
    elif choice=="5":
        break      





         
                                     
        
    