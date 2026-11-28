import numpy as np
from scipy.stats import chi2, norm
n = np.array([5, 10, 25, 50, 100])
x = chi2.ppf(0.90, n)
fi = norm.cdf(np.sqrt(2*x)
              - np.sqrt(2*n - 1))
cl = norm.cdf((x - n) / np.sqrt(2*n))
print(np.c_[n, fi, cl].round(4))
