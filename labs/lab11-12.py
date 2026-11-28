import numpy as np
from scipy.stats import t
g = np.random.default_rng(41)
B, n = 10**5, 10
c = t.ppf(0.975, n - 1) / n**0.5
for X,m in [(g.normal(10,2,(B,n)),10),
    (g.exponential(1,(B,n)),1)]:
    h = c * X.std(1, ddof=1)
    d = abs(X.mean(1) - m)
    print(round((d <= h).mean(), 4))
