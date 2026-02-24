a = int(input("Enter The Number : "))
b = int(input("Enter The Number : "))
c = int(input("Enter The Number : "))
d = int(input("Enter The Number : "))
if(a>b and a>c and a>d):
    print("a is Greater")
elif(b>a and b>c and b>d):
    print("b is Greater")
elif(c>b and c>a and c>d):
    print("c is Greater")
elif(d>b and d>c and d>a):
    print("d is Greater")