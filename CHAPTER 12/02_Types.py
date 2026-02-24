from typing import List , Tuple , Dict , Union

n : int = 5

name : str = "Harry"

def sum(a : int, b : int) -> int:
    return a+b


a = sum(3,2)
print(a)


# Lists of integers
numbers : list[int] = [1 ,2 ,3 ,4 ,5]
# Lists of Tuple
person : Tuple[int, str] = ("Harry" , 22)
# Lists of Dict
Scores : dict[str , int] = {"Harry":22,"Puse":20}