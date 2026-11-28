import numpy as np
from scipy.special import gamma
rng = np.random.default_rng(21)
e = -np.log(rng.random(10**5)) / 0.5
print(round(e.mean(), 3),
      round(e.var(ddof=1), 3))
u = rng.random(10**5)
w = 3 * (-np.log(u))**0.5
print(round(w.mean(), 3))
print(round(3 * gamma(1.5), 3))
