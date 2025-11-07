import json
class Fruit:
    def __init__(self,name :str,calories:float):
        self.name = name
        self.calories = calories


    def describe_fruits(self):
        print(self.name,self.calories,sep=" : ")

if __name__ == '__main__':
    fruits_A : Fruit = Fruit("Apple",200)
    fruits_A.describe_fruits()
    fruits_B : Fruit = Fruit("Banana",100)
    fruits_B.describe_fruits()

    with open("fruits.json",'w') as file:
        data = [{'name':fruits_A.name,'calories':fruits_A.calories},
                {'name':fruits_B.name,'calories':fruits_B.calories}]
        json.dump(data,file)

    with open("fruits.json",'r') as file:
        data = json.load(file)
        print("the data on json file : \n",data)