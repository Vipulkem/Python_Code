'''
1 for snake
-1 for water
0 for gun
'''
import random

computer = random.choice([-1,1,0])
youstr = input("Enter your Choice {'w','g','s'}: ")
yourDict = {
    "s" : 1,
    "w" : -1,
    "g" : 0
}

reverse_Dict = {
    1 : "Snake",
    -1 : "Water",
    0 :"Gun"
}


you = yourDict[youstr]


print(f"you choose {reverse_Dict[you]} and computer cohoose {reverse_Dict[computer]}")

if computer == you:
    print("its a draw")

elif computer == -1 and you == 1:
    print("you Win")

elif computer == -1 and you == 0:
    print("you louse")

elif computer == 1 and you == -1:
    print("you louse")

elif computer == 1 and you == 0:
    print("you Win")


elif computer == 0 and you == -1:
    print("you Win!")


elif computer == 0 and you == 1:
    print("you louse")


else:
    print("somthing went wrong")