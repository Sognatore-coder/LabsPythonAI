import numpy as np

# a)
arg_1 = np.full((3, 4), 3)

# b)
arg_2 = np.random.randint(0, 10, (2, 4))

# c)
print(arg_1.size)
print(arg_2.size)

# d)
concatenated = np.concatenate((arg_1, arg_2), axis=0)

# e)
arg_3 = np.array((1, 8, 6, 5, 8, 3))

# f)
arg_4 = arg_3 * 3 + 1

# g)
arg_5 = arg_3.reshape(2, 3)

# h))
min_along_axis1 = np.min(arg_5, axis=1)

# i)
mean_arg_5 = np.mean(arg_5)

# j)
arg_6 = np.arange(11) ** 2

# k)
print(arg_6[::2])

# l)
print(arg_6[::-1])

# m)
arg_6[::2] = 2

# n)
has_49 = 49 in arg_6

# o)
A = np.array([[1, -2, 3], [-4, 5, -6], [7, -8, 9]])
B = A[A < 0]