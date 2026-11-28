import numpy as np
rng = np.random.default_rng(2026)
G = rng.geometric(0.3, (10**5, 3))
s = (G - 1).sum(axis=1)  # failures
rnd = np.round
print(rnd([s.mean(), 3*.7/.3], 3))
v = 3 * .7 / .3**2       # exact
print(rnd([s.var(ddof=1), v], 2))
print(rnd([np.mean(s == 4),
          15 * .3**3 * .7**4], 4))
