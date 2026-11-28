import numpy as np
from scipy.stats import chi2
g = np.random.default_rng(45)
X = g.normal(size=(10**5, 10))
Y = g.exponential(size=(10**5, 10))
a = X.var(1, ddof=1)
b = Y.var(1, ddof=1)
print(np.round([a.var(), b.var()], 4))
print(round((a > 2).mean(), 4))
print(round(chi2.sf(18, 9), 4))
