from  functools import reduce
l = [1 , 5 , 10 , 20 , 30 , 2 , 9 , 4 , 90 , 100 , 210 , 230 ]

def greater(a , b):
    if(a>b):
        return a
    return b 

f = (reduce(greater , l ))

print(f)