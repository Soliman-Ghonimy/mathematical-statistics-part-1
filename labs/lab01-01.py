import numpy as np
rng = np.random.default_rng(2026)
x = rng.integers(0, 2, 2000)  # head=1
f = np.cumsum(x) / np.arange(1, 2001)
# counts from 0: f[99] is n = 100
print(np.round(f[[99, 1999]], 3))
