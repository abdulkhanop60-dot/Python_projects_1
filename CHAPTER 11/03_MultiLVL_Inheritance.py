class Employee:
    a = 1
class Programmer(Employee):
    b = 2
class Manager(Programmer):
     c = 3

o = Employee()
print(o.a)
# print(o.b) # Shows error because b is not in class Employee
p = Programmer()
print(o.a , p.b)  # can  Shows both 1 and 2 because Programmer is a child of Employee
i = Manager()
print(o.a , p.b , i.c)   # can  Shows  1,2 and 3 because Manager is a child of Programmer and Programmer is a child of Employee