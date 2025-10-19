class Employee:
    company = "ITC"
    def show(self):
        print(f"The name of employee {self.company} and the language is {self.language}")


class Coder:
    language = "Python"
    def printLanguage(self):
        print(f"Out of all the language here is your Language : {self.language}")

class Programmer(Employee,Coder):
    company = "ITC Info tech"

    def showLanguage(self):
        print(f"The name of employee {self.company} and the language is {self.language}")


a = Employee()
b = Programmer()

b.show()
b.showLanguage()
b.printLanguage()