from scipy.stats import chi2, t, f
print(round(chi2.ppf(0.90, 25), 3))
print(round(chi2.sf(13.5, 9), 4))
print(t.ppf(0.975, [9, 15]).round(3))
print(round(f.ppf(0.05, 10, 7), 3),
      round(1/f.ppf(0.95, 7, 10), 3))
print(round(2 * t.cdf(-1.518, 9), 3))
