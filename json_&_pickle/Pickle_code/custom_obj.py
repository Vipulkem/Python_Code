import pickle

class Fruit:
    def __init__(self, name, calories):
        self.name = name
        self.calories = calories

    def show(self):
        print(f"{self.name} : {self.calories} calories")

# Create object
apple = Fruit("Apple", 200)

# Save object
with open("fruit.pkl", "wb") as file:
    pickle.dump(apple, file)

# Load object
with open("fruit.pkl", "rb") as file:
    loaded_fruit = pickle.load(file)

loaded_fruit.show()
