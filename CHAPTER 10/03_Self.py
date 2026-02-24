class Employee:
    Language = "PY" # This is class attribute
    Salary = 1200000
    def getInfo(self):
        print(f"The Language is {self.Language} . The Salary is {self.Salary}")
    
    
    @staticmethod
    def Greet():
    # def Greet(self):
        print("GOOD MORNING")   


Harry = Employee()
Harry.Greet()
Harry.Language = "Java Script" # This is Instance attribute
print(Harry.Salary,Harry.Language)
Harry.getInfo() 
 # Can also written as 
# Employee.getInfo(Harry)