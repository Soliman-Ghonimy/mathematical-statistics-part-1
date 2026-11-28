import numpy as np
rng = np.random.default_rng(22)
N = 10**5
y, u = rng.random(N), rng.random(N)
x = y[u <= 4 * y * (1 - y)]
print(round(len(x) / N, 4))
print(round(x.mean(), 4),
      round(x.var(ddof=1), 4))
