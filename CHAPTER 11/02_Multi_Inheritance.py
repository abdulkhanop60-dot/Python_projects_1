class Employee:
    Company = "IIT"
    name = "Harry"
    def show(self):
        print(f"The Name of the Employee is {self.name} and the Compny is {self.Company}")

class Coder:
    YourLanguage = "Python" 
    def YLanguage(self):
        print(f"Ypur Language is {self.YourLanguage}")



class Programmer(Employee , Coder):
    Company = "IIT Tech"
    Language = "C"
    def Language(self , Language):
        print(f"Language of the programmer is {self.Language}") 

a = Employee()
# a.Company()
b = Programmer()
# b.Company()          
print(a.Company,b.Company , b.name)
b.show()
b.YLanguage()
b.Language