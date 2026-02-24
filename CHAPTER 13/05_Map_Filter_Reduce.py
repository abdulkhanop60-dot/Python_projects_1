from functools import reduce

# Map Function
l = [1 , 2 , 3 , 4 , 5]

square = lambda x : x*x

sqlist = map(square , l)

print(list(sqlist))


# Filter Funtion

def even(n):
    if(n%2==0):
        return True
    return False

evenlist = filter(even , l) 
print(list(evenlist))   


# reduce Funtion

def sum(a , b):
    return a + b

print(reduce(sum , l))