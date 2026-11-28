from scipy.stats import norm
Z = norm()
print(round(Z.cdf(1.5)-Z.cdf(-2), 4))
print(round(norm.cdf(28, 32, 3), 4))
print(round(32 + Z.ppf(0.05) * 3, 2))
print(round(2 * Z.cdf(-2.5), 4))
p = 2 * Z.cdf([1, 2, 3, 4]) - 1
print(p.round(5))
