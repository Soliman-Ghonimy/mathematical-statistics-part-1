import numpy as np
p = np.array([0.1, 0.3, 0.4, 0.2])
F = np.cumsum(p)
rng = np.random.default_rng(12)
u = rng.random(10**5)
X = np.searchsorted(F, u)
print(np.bincount(X) / 10**5)
