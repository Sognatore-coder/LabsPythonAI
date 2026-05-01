import numpy as np

def solve_linear():
    print("Введите a11, a12, b1")
    a11, a12, b1 = map(float, input().split())
    print("Введите a21, a22, b2")
    a21, a22, b2 = map(float, input().split())
    
    A = np.array([[a11, a12], [a21, a22]])
    b = np.array([b1, b2])
    
    det = np.linalg.det(A)
    if abs(det) < 1e-10:
        print("Система не имеет решения или имеет бесконечно много решений")
    else:
        x = np.linalg.solve(A, b)
        print(f"x = {x[0]}, y = {x[1]}")

solve_linear()