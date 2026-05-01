import numpy as np

def make_field(size):
    return np.fromfunction(lambda i, j: (i + j + 1) % 2, (size,size), dtype=np.int8)

print(make_field(4))