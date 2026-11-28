from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import expon, gamma
E = expon(scale=1/2)  # rate 2
inf = float("inf")
f = lambda x: x * E.pdf(x)
print(round(quad(f, 0, inf)[0], 4))
print(round(quad(E.sf, 0, inf)[0], 4))
g = lambda m: gamma.cdf(m, 2) - 0.5
print(round(brentq(g, 0, 5), 4))
