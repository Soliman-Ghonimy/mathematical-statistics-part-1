import numpy as np
rng = np.random.default_rng(1)
N = 10**5
x = rng.normal(3, 2, (N, 6))
u = rng.uniform(0, 6, (N, 6))
d = lambda m: (m.mean(1) - 3)**2
v = lambda m: m.var(1, ddof=1)
c = lambda m: np.corrcoef(d(m), v(m))
print(round(c(x)[0, 1], 2))
print(round(c(u)[0, 1], 2))
