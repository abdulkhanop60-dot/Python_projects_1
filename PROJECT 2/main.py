import random

n = random.randint(1 , 100)

a = -1
Gussess = 1
while(a != n):
    a = int(input("Enter Your Guess : "))
    if(a>n):
        print("Enter A Small Number.")
        Gussess +=1
    elif(a<n):
        print("Enter A Bigger Number.")
        Gussess +=1

print(f"You Guess The Right {n} Number In {Gussess} Attempt")            














# For My Practice...............


# import random

# n = random.randint(1 , 100)

# a = -1
# Gussess = 1

# while(a!=n):
#     a = int(input("Enter Your Guess : "))
#     if(a>n):
#         print("Enter Smaller Number.")
#     elif(a<n):
#         print("Enter Greater Number.")
#     Gussess += 1

# print(f"You Guess The Number {n} In {Gussess} Attempt")
