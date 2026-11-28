import numpy as np
rng = np.random.default_rng(2026)
d = rng.integers(1, 7, (10**4, 3))
p = (d.sum(1) >= 15).mean()
se = np.sqrt(p * (1 - p) / 10**4)
print(round(p, 4), round(se, 4))
print(round(20 / 216, 4))
