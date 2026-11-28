from scipy.stats import binom
ch = 2**100 / 3**75
ex = binom.sf(74, 100, 0.5)
cb = 25 / 625
print(f"{ch:.3g} {ex:.3g} {cb:.3g}")
print(round(ch / ex, 1))
print(round(cb / ex, -3))
