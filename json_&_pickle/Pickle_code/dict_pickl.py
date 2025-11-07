import pickle

data = {"name": "Abhay", "age": 35, "skills": ["Python", "Pandas", "ML"]}

# Save (pickle) data to file
with open("data.pkl", "wb") as file:
    pickle.dump(data, file)

# Load (unpickle) data from file
with open("data.pkl", "rb") as file:
    loaded_data = pickle.load(file)

print("Loaded Data:", loaded_data)