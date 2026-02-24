with open("this.txt") as f:
    content = f.read()
with open("that.txt") as f:
    contents = f.read()
if(content==contents):
    print("Yes They are same")
else:
    print("No they are not same")            