import numpy as np

n, m = 5, 4
A = np.random.rand(n, m)
B = np.random.rand(m)
C = np.random.rand(m, n)
D = np.random.rand(m)

result = 5 * (A @ B) + C.T @ D

print("Результат:", result)
print("Размер результата:", result.shape)