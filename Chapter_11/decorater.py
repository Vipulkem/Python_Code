class Employee:
    a = 1


    @classmethod
    def show(cls):
        print(f"the class attribute of a is {cls.a}")


    @property
    def name(self):
        return f"My name is {self.fname} {self.lname}"
    


    @name.setter
    def name (self,value):
        # self.ename = value
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]


e = Employee()
e.a = 45

e.name = "Vipul Kem"
print(e.name)

e.show()