import pickle

fruits = {"Apple": 200, "Banana": 150, "Mango": 120}
numbers = [1, 2, 3, 4, 5]

with open("multi.pkl", "wb") as file:
    pickle.dump((fruits, numbers), file)   # Save tuple of two objects

with open("multi.pkl", "rb") as file:
    fruits_data, num_data = pickle.load(file)

print("Fruits:", fruits_data)
print("Numbers:", num_data)
