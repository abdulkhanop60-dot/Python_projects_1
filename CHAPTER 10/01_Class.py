class Employee:
    Language = "PY" # This is class attribute
    Salary = 1200000


Harry = Employee()
Harry.name = "Harry" # This is Instance attribute
print(Harry.name,Harry.Salary,Harry.Language) 

Rohan = Employee()
Rohan.name = "Rohan"  # This is Instance attribute
print(Rohan.name, Rohan.Language,Rohan.Salary)

# Here Name is Instance attribute and Language and Salary is Class attribute