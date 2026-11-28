import numpy as np
from scipy import stats
lam = 2.24; x = np.arange(61)
P = stats.poisson(lam)
print(round(P.cdf(4), 4))   # (a)
print(round(P.sf(5), 4))  # P(X>5)
f = P.pmf(x)
h = np.sum(np.minimum(x, 5) * f)
print(round(h, 4))          # hired
print(round(100*(lam-h)/lam, 2))
