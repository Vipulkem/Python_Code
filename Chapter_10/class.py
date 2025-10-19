class Employee:
    language = "py"  # This is an class attribute
    salary = 1200000


harry = Employee()
harry.name = "Harry"  # this is an instance/object attribute
print(harry.name,harry.language,harry.salary)


rohan = Employee()
rohan.name = "Rohan Rao"
print(rohan.name,rohan.language,rohan.salary)