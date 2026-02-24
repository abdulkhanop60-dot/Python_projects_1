with open("log.txt") as f:
    lines = f.readlines()
lineno = 1
for line in lines:
    if "Python" in line:
        print(f"Yes Python is present in lineno : {lineno}")
        break
    lineno +=1
else:
    print("no")        

