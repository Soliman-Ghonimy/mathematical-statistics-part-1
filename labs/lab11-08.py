import numpy as np
rng = np.random.default_rng(24)
n = 5 * 10**4
r = (-2 * np.log(rng.random(n)))**.5
a = 2 * np.pi * rng.random(n)
z = np.r_[r*np.cos(a), r*np.sin(a)]
print(np.round([z.mean(),z.std()], 3))
print(round((abs(z)>1.96).mean(), 4))
s = rng.random((10**5, 12)).sum(1) - 6
print(round((abs(s) > 3).mean(), 5))
