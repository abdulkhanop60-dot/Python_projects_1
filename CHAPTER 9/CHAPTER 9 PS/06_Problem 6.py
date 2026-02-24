with open("log.txt" , "r") as f:
    content = f.read()
if("Python" in content):
    print("Yes Python Is Present In File")
else:
    print("No Python Is Present In File")        