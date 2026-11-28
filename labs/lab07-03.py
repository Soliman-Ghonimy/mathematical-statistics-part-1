import numpy as np
rng = np.random.default_rng(1)
z = rng.standard_normal((2, 10**6))
x = 25 + 3 * z[0]
y = 35 + 4 * (0.8*z[0] + 0.6*z[1])
r = np.corrcoef(x, y)[0, 1]
p = np.mean((x > 28) & (y > 40))
print(round(r, 3))
print(round(p, 4))
