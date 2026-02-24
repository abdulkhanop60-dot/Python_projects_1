class Programmer:
    company = "Microsoft"
    def __init__(self , name , salary , pin):
        self.name = name
        self.salary = salary
        self.pin = pin  
harry = Programmer("Harry" , 1200000 , 12111)          
print(harry.name , harry.salary , harry.pin , harry.company)   
Rohan = Programmer("Rohan" , 190000 , 90111)
print(Rohan.name , Rohan.salary , Rohan.pin , Rohan.company)     