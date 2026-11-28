from scipy.integrate import quad
import scipy.stats as st
d, P = st.uniform.pdf, st.poisson.pmf
s = 1.5
g = lambda y: d(s - y) * d(y)
f = quad(g, max(0, s-1), min(1, s))[0]
print(round(f, 4))
k = range(5)
p = sum(P(j,2)*P(4-j,3) for j in k)
print(round(p, 4), round(P(4, 5), 4))
