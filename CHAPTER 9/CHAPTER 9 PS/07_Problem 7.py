with open("log.txt", "r") as f:
    lines = f.readlines()
lineno = 1    
for line in lines:
    if("Python" in line):
        print(f"Yes Python Is Present.. Line no : {lineno}")
        break
    lineno +=1
else:
    print("No Python Is Present..")        
