class Programmer:
    company = "Microsoft"
    def __init__(self,name,salary,pincode):
        self.name = name
        self.salary = salary
        self.pincode = pincode


p = Programmer("Vipul",140000,250222)
s = Programmer("Shivam",1900000,501523)

print(p.name,p.company,p.salary,p.pincode)
print(s.name,s.company,s.salary,s.pincode)