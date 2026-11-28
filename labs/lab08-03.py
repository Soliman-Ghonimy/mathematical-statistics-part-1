import numpy as np
from scipy.stats import binom
p = 1 - np.exp(-1)
print(round(binom.cdf(2, 5, p), 4))
m = 1000 * sum(1/np.arange(3, 6))
print(round(m, 1))
rng = np.random.default_rng(1)
x = rng.exponential(1000, (10**5, 5))
t3 = np.sort(x, axis=1)[:, 2]
print(round(t3.mean()))
