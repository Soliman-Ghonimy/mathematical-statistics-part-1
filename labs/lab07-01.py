from scipy.integrate import dblquad
f = lambda y, x: (6 - x - y) / 8
lo = lambda x: max(2, 3 - x)
hi = lambda x: min(4, 4 - x)
v, err = dblquad(f, 0, 2, lo, hi)
print(round(v, 4))
