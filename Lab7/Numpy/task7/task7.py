import numpy as np

a = np.random.rand(4, 1, 3)
b = np.random.rand(12, 1)
print((a * b).shape)