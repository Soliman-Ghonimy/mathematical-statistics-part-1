from scipy.stats import weibull_min
from scipy.stats import lognorm
W = weibull_min(1.5, scale=1e4)
print(round(W.sf(5000), 4))
T = lognorm(0.6, scale=3)
print(round(T.sf(8), 4))
print(round(W.ppf(0.10), 1))
