n = int(input("Enter the number for Factorial : "))

fact = 1
for i in range(1 , n+1):
    fact *=i
print(f"Factorial of number {n} is {fact}")    