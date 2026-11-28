import numpy as np
g = np.r_[0, np.full(6, 1/6)]
s = np.convolve(g, g)    # P(S=0..12)
print(np.round(s[[7, 10]], 4))
