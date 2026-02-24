l = ["words" , "good" , "happy" , "crazyyy"]
with open("file.txt") as f:
    content = f.read()

for i in l:
    content = content.replace(i , "#" * len(i))


with open("file.txt" , "w") as f: 
    f.write(content)  

