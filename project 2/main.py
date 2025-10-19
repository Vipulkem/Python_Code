import random

n = random.randint(1,100)
a = -1 # never het this situation


guess = 0
while (a != n):
    guess +=1
    a = int(input("Guess a number : "))

    if a>n:
        print("guess lewer number please!")
    else:
        print("guess higher number please!")

print(f"You guess the number {n} correctly in {guess} attempts")