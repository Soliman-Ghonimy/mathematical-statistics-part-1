import numpy as np
g = np.random.default_rng(33)
L = g.exponential(1000, (10**5, 5))
P = [[0,3], [1,4], [0,2,4], [1,2,3]]
T = [L[:, p].min(1) for p in P]
S = np.max(T, 0)
se = S.std(ddof=1) / len(S)**.5
print(np.round([S.mean(), se], 1))
print(round((S > 1000).mean(), 4))
print(round(1000*(1+2/3-5/4+2/5), 1))
