try:
    a = int(input("Enter A Number : "))
    print(a)

except Exception as e:
    print("Enter Valid Number")  

else:   # Runs when try is successful otherwise not run
    print("Hey I am Else")      