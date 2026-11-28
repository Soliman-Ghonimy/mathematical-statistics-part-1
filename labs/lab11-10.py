import numpy as np
rng = np.random.default_rng(32)
C = rng.random((10**5, 5)) < 0.9
c1, c2, c3, c4, c5 = C.T
w = (c1&c4) | (c2&c5) | (c1&c3&c5) \
    | (c2&c3&c4)
print(round(w.mean(), 5))
p = 0.9
r = 2*p**2 + 2*p**3 - 5*p**4 + 2*p**5
print(round(r, 5))
