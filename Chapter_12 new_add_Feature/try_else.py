# if try block sucessifully run the it goes to else block

try:
    a = int(input("Enter the number : "))

except Exception as e:
    print(e)

else:
    print("i am inside else")