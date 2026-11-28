import numpy as np
from scipy.stats import norm
g = np.random.default_rng(52)
print((g.normal(size=10**5)>4).mean())
y = g.normal(4, 1, 10**5)
w = norm.pdf(y) / norm.pdf(y, 4)
v = (y > 4) * w
se = v.std(ddof=1) / len(v)**.5
print(f"{v.mean():.4g} {se:.4g}")
print(f"{norm.sf(4):.4g}")
