with open("file.txt") as f:
    content = f.read()
with open("file.txt" , "w") as f:
    content = content.replace("donkey" , "#####")
    f.write(content)
