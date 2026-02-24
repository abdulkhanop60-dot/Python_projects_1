import random

def game():
    print("You Are Playing The Game...")
    score = random.randint(1 , 72)
    #Fetch The hiscore
    with open("hiscore.txt") as f:
        hiscore = f.read()
        if(hiscore != ""):
            hiscore = int(hiscore)
        else:
            hiscore = 0
    print(f"Your Score = {score}")
    if(score>hiscore):   
        with open("hiscore.txt" , "w") as f:
            f.write(str(score))
    return score

game()            
