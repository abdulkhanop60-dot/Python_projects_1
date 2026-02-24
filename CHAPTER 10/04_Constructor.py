class Employee:
    Language = "PY" # This is class attribute
    Salary = 1200000
    def __init__(self , name , Language , Salary):  #Dunder methode which is automatically called
        self.name = name
        self.Language = Language
        self.Salary = Salary
        print("I am Creating Program")

    def getInfo(self):
        print(f"The Language is {self.Language} . The Salary is {self.Salary}")
    
    @staticmethod
    def Greet():
    # def Greet(self):
        print("GOOD MORNING")   


Harry = Employee("Harry",180000,"JavaScript")
# Harry.name = "Harry"
print(Harry.name, Harry.Salary,Harry.Language)

# Rohan = Employee()
