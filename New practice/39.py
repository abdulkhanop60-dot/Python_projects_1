with open("poem.txt" , "r") as f:
    content = f.read()
    if "Twinkle" in content:
        print("Yes Twinkle is present in file")
    else:
        print("No Twinkle is not present in file")    