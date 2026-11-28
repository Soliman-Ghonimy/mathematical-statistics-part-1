from scipy.stats import gamma, beta
from scipy.stats import binom
X = gamma(4, scale=1/0.5)
print(round(X.sf(12), 4))
print(round(X.ppf(0.99), 4))
print(round(beta.sf(0.2, 2, 18), 4))
print(round(binom.cdf(1, 19, 0.2), 4))
