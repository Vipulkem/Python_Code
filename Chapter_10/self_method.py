class Employee:
    language = "py"  # This is an class attribute
    salary = 1200000

    def getInfo(self):
        print(f"The Language is {self.language}. the salary is {self.salary}")

    @staticmethod # this is a static method here we can  not pass any argument
    def greet():
        print("ppd Morning")

harry = Employee()
harry.getInfo()
harry.greet()
harry.language = "Java Script"  # this is an instance/object attribute
print(harry.language,harry.salary)
