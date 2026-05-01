import numpy as np

X = np.array([[-3, 4, 1],
              [4, 3, 1]])
y = np.array([10, 12])
lambda_ = 0.1
I = np.eye(3)

theta = np.linalg.inv(X.T @ X + lambda_ * I) @ X.T @ y
print(theta)