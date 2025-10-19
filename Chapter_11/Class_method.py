class Employee:
    a = 1


    def view(self):
        print(f"the value of a is  {self.a}")

    @classmethod
    def show(self):
        print(f"the value of a is  {self.a}")

e = Employee()
e.a = 67

e.view()
e.show()