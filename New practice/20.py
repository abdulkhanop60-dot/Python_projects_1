Marks1 = int(input("Enter Maths Marks : "))
Marks2 = int(input("Enter English Marks : "))
Marks3 = int(input("Enter Urdu Marks : "))

Total_Percentage = ((Marks1 + Marks2 + Marks3)/300)*100

if (Total_Percentage>40 and Marks1>33 and Marks2>33 and Marks3>33):
    print("You are Pass" , Total_Percentage)
else:
    print("You are Fail" , Total_Percentage)    