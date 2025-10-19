class Employee:
        
    salary = 234
    increment = 20

    @property
    def salaryAfterIncreent(self):
        return (self.salary + self.salary*self.increment/100)

    @salaryAfterIncreent.setter
    def salaryAfterIncreent(self,salary):
        self.increment = ((salary/self.salary) - 1)*100
 





e = Employee()
e.salaryAfterIncreent = 290.90
print(e.increment)

