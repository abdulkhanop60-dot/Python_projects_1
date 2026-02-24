with open("this.txt") as f:
    content1 = f.read()
with open("this_copy.txt") as f:
    content2 = f.read()
if(content1==content2):
    print("Yes these files are identical and same...")
else:
     print("No these files are identical and same...")           