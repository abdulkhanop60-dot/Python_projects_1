import random 

computer = random.choice([-1 , 0 , 1])
youstr = input("Enter your choice : ")
youdict = {"s" : 1 , "w" : 0 , "g" : -1}
reversedict = {1 : "Snake" , 0 : "Water" , -1 : "Gun"}
you = youdict[youstr]
print(f"Your choice is {reversedict[you]}\n Computer choose {reversedict[computer]}")
if(computer==you):
    print("Its Draw.")  
elif(computer==1 and you==0):
    print("You Lose!")      
elif(computer==1 and you==-1):
    print("You Win!")
elif(computer==0 and you==1):
    print("You Win!")
elif(computer==0 and you==-1):
    print("You Lose!")
elif(computer==-1 and you==0):
    print("You Win!")
elif(computer==-1 and you==1):
    print("You Lose!")
else:
    print("Invalid Choice!!!")    

