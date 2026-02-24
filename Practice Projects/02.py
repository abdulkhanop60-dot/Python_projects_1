pas = input("Enter Your Password : ")

if(len(pas)<6):
    print("Week")
elif(pas.isalpha() or pas.isdigit()):
    print("Week")
elif(pas.isalnum()):
    print("Medium")
else:
    print("Strong")            