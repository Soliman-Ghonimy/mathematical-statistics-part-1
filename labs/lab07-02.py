import numpy as np
rng = np.random.default_rng(1)
def miner(t=0):
    while True:
        d = rng.integers(1, 4)
        if d == 1: return t + 3
        t += (0, 5, 7)[d - 1]
x = [miner() for _ in range(10**5)]
print(round(np.mean(x), 1))
