import numpy as np
g = np.random.default_rng(51)
U = g.random(10**5); V = U**2
h = np.exp(V)
a = (h + np.exp((1 - U)**2)) / 2
print(round(h.var() / (2*a.var()), 2))
b = np.cov(h, V)[0, 1] / V.var(ddof=1)
cv = h - b * (V - 1/3)
r = h.var() / cv.var()
print(np.round([b, r, cv.mean()], 4))
