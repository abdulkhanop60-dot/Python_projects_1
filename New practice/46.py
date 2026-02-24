with open("this.txt") as f:
    content = f.read()
with open("That.txt" , "w") as f:
    f.write(content)   