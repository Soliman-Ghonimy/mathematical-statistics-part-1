import numpy as np
pr, se, sp = 0.01, 0.95, 0.90
pos = pr * se + (1 - pr) * (1 - sp)
print(round(pr * se / pos, 4))
rng = np.random.default_rng(2026)
A = rng.random(10**6) < pr  # defect?
p = np.where(A, se, 1 - sp)
s = rng.random(10**6) < p   # signal +
print(round(A[s].mean(), 4))
