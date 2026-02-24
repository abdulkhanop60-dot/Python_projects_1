# f = open("file.txt")
# print(f.read())
# f.close()
# We can write this statement as:

with open("file.txt") as f:
    print(f.read())

# you don't have to expilicity close the file    