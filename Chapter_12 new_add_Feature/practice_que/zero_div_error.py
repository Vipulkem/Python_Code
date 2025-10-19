try:
    a = int(input("Enter the number a : "))
    b = int(input("Enter the number b : "))
    print(a/b)
except ZeroDivisionError as e:
    print("Zero is not possible")