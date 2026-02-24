with open("log.txt") as f:
    content = f.read()
    if "Python" in content:
        print("Yes python is present")
    else:
        print("Phython is not present")    