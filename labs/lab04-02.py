import numpy as np
x = np.arange(1, 7)     # die
p = np.full(6, 1/6)
mu = (x * p).sum()
m = lambda r: ((x - mu)**r * p).sum()
print(np.round([mu, m(2)], 4))
print(round(m(3) / m(2)**1.5, 4))
print(round(m(4) / m(2)**2 - 3, 4))
