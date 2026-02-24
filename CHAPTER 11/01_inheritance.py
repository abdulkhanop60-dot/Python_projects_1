class Employee:
    Company = "IIT"
    def show(self , name , salary):
        print(f"The Name of the Employee is {self.name} and the salary is {self.salary}")

# class Programmer:
#     Company = "IIT Tech"
#     def show(self , name , salary):
#         print(f"The Name of the Employee is {self.name} and the salary is {self.salary}")
#     def Language(self , Language):
#         print(f"Language of the programmer is {self.Language}")  
class Programmer(Employee):
    Company = "IIT Tech"
    def Language(self , Language):
        print(f"Language of the programmer is {self.Language}") 

a = Employee()
# a.Company()
b = Programmer()
# b.Company()          
print(a.Company,b.Company)