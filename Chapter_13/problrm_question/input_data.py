name = input("Enter name : ")
marks = int(input("Enter the marks  :  "))
phone = int(input("Enter the Phone No.  :  "))


s = f"the name of the student is {name}, his marks are {marks}, and phone number is {phone}"
print(s)


b = "The name of the student is {}, his markes are {} and phone number is {} ".format(name,marks,phone)
print(b)