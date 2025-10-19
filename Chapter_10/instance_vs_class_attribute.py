class Employee:
    language = "py"  # This is an class attribute
    salary = 1200000


harry = Employee()
harry.language = "Java Script"  # this is an instance/object attribute
print(harry.language,harry.salary)
