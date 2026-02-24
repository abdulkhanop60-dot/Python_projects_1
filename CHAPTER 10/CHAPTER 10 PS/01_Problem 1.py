class Programmer:
    Company = "Microsoft"
    def __init__(self , name , salary , pincode):
        self.name = name
        self.salary = salary
        self.pincode = pincode

p = Programmer("Harry" , 190000 , 4520)
print(p.Company , p.name , p.salary , p.pincode)        

r = Programmer("Rohan" , 150000 , 1120)
print(r.Company , r.name , r.salary , r.pincode)        