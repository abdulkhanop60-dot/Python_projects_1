a = int(input("Enter The Number : "))
b = int(input("Enter The  Second Number : "))

if(b == 0):
    raise ZeroDivisionError("Hey our program is not meant number divided by zero..")
else:    
    print(f"The Answer Of a/b is : {a/b}")