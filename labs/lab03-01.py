import numpy as np
p = np.array([0.6, 0.3, 0.1])
print(np.cumsum(p))   # F at 1, 2, 3
x = np.array([1, 2, 3])  # mass points
# F(2.5): add p over points <= 2.5
print(round(p[x <= 2.5].sum(), 4))
