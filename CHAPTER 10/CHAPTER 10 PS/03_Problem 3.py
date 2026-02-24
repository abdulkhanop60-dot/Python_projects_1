class demo:
    a = 4

ob = demo()
print(ob.a)  # Print the class attribute because instance attribute is not present
print(ob.a)
ob.a = 0     # Print the instance attribute because instance attribute is  present
print(demo.a)# Prints the class attribute