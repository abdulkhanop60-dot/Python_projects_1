p1 = "Make a lot of money"
p2 = "Buy now"
p3 = "Subscribe this"
p4 = "Click here"
message = input("Enter your comment : ")
if (p1 in message) or (p2 in message) or (p3 in message) or (p4 in message):
    print("This is spam")
else:
    print("This is not spam")    