import numpy as np
print("Array Creation")
a = np.array([1, 2, 3])
print("1D array 'a':", a)
b = np.array([(1.5, 2, 3), (4, 5, 6)], dtype=float)
print("2D array 'b':\n", b)
c = np.array([[(1, 2, 3), (4, 5, 6)], [(3, 2, 1), (4, 5, 6)]], dtype=int)
print("3D array 'c':\n", c)