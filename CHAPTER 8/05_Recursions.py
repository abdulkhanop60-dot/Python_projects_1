'''
Factotail(0)=1
Factotail(1)=1
Factotail(2)=2*1
Factotail(3)=3*2*1
Factotail(4)=4*3*2*1
Factotail(5)=5*4*3*2*1
Factotail(n)=n*n-1*.......*3*2*1
Factorial(n)= n * Factorail(n-1)

'''

def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)    

n = int(input("Enter The Number : "))
print(f"Factorail Of Number Is : {factorial(n)}")
