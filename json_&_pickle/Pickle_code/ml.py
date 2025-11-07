import pickle
from sklearn.linear_model import LinearRegression

# Create and train a simple model
X = [[1], [2], [3]]
y = [2, 4, 6]
model = LinearRegression()
model.fit(X, y)

# Save the model
with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

# Load the model and predict
with open("model.pkl", "rb") as file:
    loaded_model = pickle.load(file)

print("Prediction for 4:", loaded_model.predict([[4]]))
