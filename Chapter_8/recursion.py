def fact(num):
    if num == 1 or num ==0:
        return 1
    else:
        return num*fact(num-1)
    
num = int(input("Enter the number for factorial : "))
f = fact(num)
print(f"the Factorial of th number {num} is : {f}")