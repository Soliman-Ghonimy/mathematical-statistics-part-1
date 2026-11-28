import numpy as np
from scipy import stats
n, p = 10, 0.01
# sf(x) = P(X > x)
exact = stats.binom.sf(1, n, p)
print(round(exact, 5))  # P(X >= 2)
rng = np.random.default_rng(2026)
x = rng.binomial(n, p, size=10**6)
print(round(np.mean(x >= 2), 5))
