import numpy as np
from scipy.special import gamma
rng = np.random.default_rng(1)
u = rng.random(10**5)
x = -np.log(1 - u) / 2
w = 3 * (-np.log(1 - u))**(1/1.5)
print(round(x.mean(), 2))
print(round(w.mean(), 2))
print(round(3 * gamma(1 + 1/1.5), 3))
