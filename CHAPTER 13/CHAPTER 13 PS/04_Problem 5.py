def divisible5(n):
    if(n%5==0):
        return True
    return False    


a = [1 , 5 , 10 , 20 , 30 , 2 , 9 , 4 , 90 , 100 , 210 , 230 ]

fil = list(filter(divisible5 , a))

print(fil)