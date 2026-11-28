import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(31)
for N in [10**2, 10**4, 10**6]:
    v = np.exp(rng.random(N)**2)
    m, se = v.mean(), v.std()/N**.5
    print(N, round(m,5), round(se,5))
f = lambda x: np.exp(x**2)
print(round(quad(f, 0, 1)[0], 6))
