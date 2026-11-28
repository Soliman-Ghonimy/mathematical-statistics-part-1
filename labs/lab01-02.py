import numpy as np
d = np.arange(1, 7)
s = np.add.outer(d, d)  # 36 sums
print(round(np.mean(s == 11), 4))
k = np.isin(s, [7, 11])  # 7 or 11
print(round(k.mean(), 4))
rng = np.random.default_rng(2026)
t = rng.integers(1, 7, (10**5, 2))
k2 = np.isin(t.sum(axis=1), [7, 11])
print(round(k2.mean(), 4))
