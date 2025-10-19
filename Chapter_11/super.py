class Employee:
    def __init__(self):
        print("Constructor of Employee")
    a = 1

class Programmer(Employee):
    def __init__(self):
        print("Constructor of Programmer")
    b = 2

class Manager(Programmer):
    def __init__(self):
        super().__init__()   #Acess the property of super class
        print("Constructor of Manager")
    c = 3

obj = Manager()
print(obj.a)
print(obj.b)
print(obj.c)