import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
# Data
X = np.array([1, 2, 3, 4, 5, 6, 7]).reshape(-1, 1)
Y = np.array([50, 55, 65, 70, 75, 85, 95])

# Model
model = LinearRegression()
model.fit(X, Y)
Y_pred = model.predict(X)

# Plot
plt.figure(figsize=(6, 5))
plt.scatter(X, Y)
plt.plot(X, Y_pred)

# Annotate predicted values
for i in range(len(X)):
    plt.text(X[i], Y_pred[i], f"{Y_pred[i]:.1f}")

# Labels and title
plt.title("Regression plot with predicted values")
plt.xlabel("Hours studied")
plt.ylabel("Marks")
plt.legend()

plt.show()

