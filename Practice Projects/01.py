import random

computer = random.randint(1 , 100)
a = 0
gussess = 1

while True:
    a = int(input("Enter The Number : "))
    if(a>computer):
        print("Enter Smaller Number!")
        gussess +=1
    elif(a<computer):
        print("Enter Greater Number!")
        gussess +=1
    else:
        print(f"Congrats!!.You Guess The Number {computer} in {gussess} Attempts")
                
