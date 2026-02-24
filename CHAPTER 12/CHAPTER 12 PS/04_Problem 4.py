try:

    a = int(input("Enter Number 1 : "))
    b = int(input("Enter Number 2 : "))
    print(a/b)
except ZeroDivisionError as z:
    print("Infinite")
