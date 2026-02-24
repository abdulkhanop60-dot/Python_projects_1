# If it show error then in simple program we can not write anything after that program and if we use try then we can write anuthing after that program

try:
    a = int(input("Enter A Number : "))
    print(a)
except ValueError as v:
    print(v)
    print("Heyyy")

except Exception as e:
    print("Enter Valid Number")  
print("Thank You")      