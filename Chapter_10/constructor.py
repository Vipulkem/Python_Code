class Employee:
    language = "python"
    salary = 1200000

    def __init__(self,name,salary,language):  # dunder method which is automatically called
        self.name = name
        self.language = language
        self.salary = salary
        print("i am creating an object")

    def getInfo(self):
        print(f"the Employee is {self.name},the language is {self.language}, the salary is {self.salary}")


    @staticmethod
    def greet():
        print("good morning")

harry = Employee("Rohan",1300000,"javaScript") # init is called when class is created
harry.getInfo()