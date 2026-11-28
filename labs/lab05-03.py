import numpy as np
from scipy import stats
n, p = 500, 0.15
N = stats.norm(n*p, (n*p*(1-p))**0.5)
B = stats.binom(n, p)
ap = [N.cdf(80.5) - N.cdf(79.5),
      N.cdf(80.5), N.cdf(59.5)]
ex = [B.pmf(80), B.cdf(80), B.cdf(59)]
print(np.round(ap, 4))
print(np.round(ex, 4))
