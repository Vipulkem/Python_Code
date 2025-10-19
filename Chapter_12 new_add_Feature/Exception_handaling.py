# try:
#     a = int(input("Hey, Enter a number : "))

# except Exception as e:
#     print(e)

a = int(input("Enter the number : "))
b = int(input("Enter the number : "))

if (b==0):
    raise ZeroDivisionError("hey, Division by Zero is not possible")
else:
    print(f'the division is {a/b}')