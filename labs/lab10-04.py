import numpy as np
rng = np.random.default_rng(1)
x = rng.exponential(2, (10**5, 50))
r = 1 / x.mean(1)
print(round(r.mean(), 3),
      round(r.std(ddof=1), 3))
print(round(0.5 / np.sqrt(50), 4))
