marks1 = int(input("Enter Your Maths Marks : "))
marks2 = int(input("Enter Your Physics Marks : "))
marks3 = int(input("Enter Your Computer Marks : "))
Total_Percentage = (marks1 + marks2 + marks3)/300 *100
if(Total_Percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("You are Pass",Total_Percentage)
else:
    print("You Fali",Total_Percentage)    