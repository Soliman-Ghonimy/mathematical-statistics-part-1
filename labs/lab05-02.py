import numpy as np
from scipy import stats
n, p = 40, 0.05
f = stats.binom.pmf(range(5), n, p)
# Python counts from 0: f[2] is x=2
print(np.round(f, 4))
print(round(1 - f[:4].sum(), 4)) # (a)
print(round(f[2]**3, 4))         # (c)
