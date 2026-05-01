import numpy as np

arr = np.linspace(-2*np.pi, 2*np.pi, 1000)
result = np.sin(arr)**2 + np.cos(arr)**2
print(np.all(np.isclose(result, 1)))