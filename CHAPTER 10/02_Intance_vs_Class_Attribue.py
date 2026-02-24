class Employee:
    Language = "PY" # This is class attribute
    Salary = 1200000


Harry = Employee()
Harry.Language = "Java Script" # This is Instance attribute
print(Harry.Salary,Harry.Language) 