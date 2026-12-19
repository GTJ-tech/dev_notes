"""NumPy basics: creating arrays and inspecting them."""

import numpy as np

# creating arrays
a = np.array([10, 20, 30, 40])
print(a, a.shape, a.dtype, a.ndim)

m = np.array([[1, 2, 3],
              [4, 5, 6]])
print(m.shape)

print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))
print(np.zeros(3), np.ones((2, 2)))
