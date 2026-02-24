class Employee:
    Salary = 234
    increment = 20
    @property
    def SalaryAfterIncrement(self):
        return (self.Salary + self.Salary * (self.increment/100))
    @SalaryAfterIncrement.setter
    def SalaryAfterIncrement(self , Salary):
        self.increment = (Salary/self.Salary - 1)*100
    


e = Employee()
print(e.SalaryAfterIncrement) 
print(e.increment)



# EASY METHODE FROM CHATGPT

# class Employee:
#     def __init__(self, salary, increment):
#         self.salary = salary
#         self.increment = increment

#     def get_new_salary(self):
#         return self.salary + self.salary * (self.increment / 100)

#     def set_increment_from_new_salary(self, new_salary):
#         self.increment = (new_salary / self.salary - 1) * 100


# e = Employee(234, 20)
# print(e.get_new_salary())  # 280.8
# e.set_increment_from_new_salary(300)
# print(e.increment)         # 28.205...

















