n = int(input("Enter The Number to check : "))

for i in range(2 , n):
    if (n%i==0):
        print(f"{n} is not a prime number ")
        break
else:
    print(f"{n} is a prime number")