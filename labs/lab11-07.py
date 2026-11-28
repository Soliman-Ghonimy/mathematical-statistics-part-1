import numpy as np
rng = np.random.default_rng(23)
N = 10**5
s = rng.choice([-1, 1], N)
y = -np.log(rng.random(N)) * s
u = rng.random(N)
x = y[u <= np.exp(-(abs(y)-1)**2/2)]
print(round(len(x) / N, 4))
print(np.round([x.mean(),x.std()], 4))
print(round((np.pi/2/np.e)**.5, 4))
