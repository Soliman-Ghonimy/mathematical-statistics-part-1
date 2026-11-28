from scipy.stats import expon
T = expon(scale=40)  # scale = mean
print(round(T.cdf(30), 4))
print(round(T.sf(60), 4))
print(round(T.ppf(0.90), 4))
