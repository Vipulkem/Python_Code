import pickle

fruits = ["Apple", "Banana", "Mango"]

with open("fruits.pkl", "wb") as file:
    pickle.dump(fruits, file)

with open("fruits.pkl", "rb") as file:
    fruits_list = pickle.load(file)

print("Fruits from pickle file:", fruits_list)
