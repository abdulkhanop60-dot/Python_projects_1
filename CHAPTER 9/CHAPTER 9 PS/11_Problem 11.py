with open("old.txt") as f:
    content1 = f.read()

with open("Renamed_By_Python.txt", "w") as f:
    f.write(content1)    