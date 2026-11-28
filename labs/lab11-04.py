import numpy as np
rng = np.random.default_rng(13)
N = 10**5
u = rng.random(N)
g = np.floor(np.log(u) / np.log(0.8))
print(round(g.mean(), 3))
E = rng.exponential(1/3, (N, 20))
k = (E.cumsum(1) <= 1).sum(1)
print(round(k.mean(), 3),
      round(k.var(ddof=1), 3))
