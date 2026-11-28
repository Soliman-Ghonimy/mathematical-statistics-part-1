from scipy.integrate import quad
from scipy import stats
h = lambda x: x**2 / 18
print(round(quad(h, -1, 1)[0], 4))
E = stats.expon(scale=1/2)  # rate 2
print(round(E.cdf(3) - E.cdf(1), 4))
def f(x):  # car dealer density
    if x <= 12: return (x + 1) / 123
    return 1170 / 123 / x**2
print(round(quad(f, 8, 14)[0], 4))
