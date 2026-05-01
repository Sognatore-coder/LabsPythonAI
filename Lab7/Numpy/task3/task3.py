import numpy as np

def super_sort(rows, cols):
    A = np.random.randint(1, 101, (rows, cols))
    B = A.copy()
    for j in range(cols):
        if j % 2 == 0:
            B[:, j] = np.sort(B[:, j])
        else:
            B[:, j] = np.sort(B[:, j])[::-1]
    return A, B

print(super_sort(3,4))