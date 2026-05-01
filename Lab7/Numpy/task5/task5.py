import numpy as np
import timeit

n = 100
A = np.random.rand(n, n)
B = np.random.rand(n, n)

def mult_manual(A, B):
    n = len(A)
    C = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s += A[i][k] * B[k][j]
            C[i][j] = s
    return C

def el_mult_manual(A, B):
    n = len(A)
    C = [[A[i][j] * B[i][j] for j in range(n)] for i in range(n)]
    return C

def np_mult(A, B):
    return np.dot(A, B)

def np_el_mult(A, B):
    return A * B

t1 = timeit.timeit(lambda: mult_manual(A, B), number=1)
t2 = timeit.timeit(lambda: el_mult_manual(A, B), number=1)
t3 = timeit.timeit(lambda: np_mult(A, B), number=1)
t4 = timeit.timeit(lambda: np_el_mult(A, B), number=1)

print(f"Матричное (ручное): {t1:.4f} сек")
print(f"Поэлементное (ручное): {t2:.4f} сек")
print(f"Матричное (numpy): {t3:.4f} сек")
print(f"Поэлементное (numpy): {t4:.4f} сек")
print(f"Ускорение matmul: {t1/t3:.1f}x")
print(f"Ускорение elmul: {t2/t4:.1f}x")